import datetime
import os
import psycopg2
from flask import Flask, jsonify, request, redirect, render_template_string, url_for

app = Flask(__name__)

SLOTS = ["09:00-11:00", "11:00-13:00", "13:00-15:00"]


def get_conn():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "appdb"),
        user=os.getenv("DB_USER", "appuser"),
        password=os.getenv("DB_PASSWORD", "changeme"),
    )


PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>LabBook — Laboratory Booking</title>
  <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
<header>
  <a class="brand" href="/">LabBook</a>
  <nav>
    <a href="/" class="{{ 'on' if page == 'book' }}">Book</a>
    <a href="/bookings" class="{{ 'on' if page == 'bookings' }}">All bookings</a>
  </nav>
</header>
<main>
  {% if error %}<p class="msg bad">{{ error }}</p>{% endif %}

  {% if page == 'book' %}
  <div class="layout">
    <section class="card">
      <div class="bar">
        <h2>Equipment Availability</h2>
        <span id="availDate" style="color:var(--mute);font-size:.9rem">{{ day }}</span>
      </div>
      <div class="scroll">
        <table class="grid">
          <thead>
            <tr>
              <th>Equipment</th>
              {% for s in slots %}<th>{{ s }}</th>{% endfor %}
            </tr>
          </thead>
          <tbody id="availBody">
          {% for e in equipment %}
          <tr>
            <td><strong>{{ e[1] }}</strong></td>
            {% for s in slots %}
              {% if (e[0], s) in taken %}
                <td class="busy">Booked</td>
              {% else %}
                <td><a class="free {{ 'sel' if e[0] == sel_eq and s == sel_slot }}" data-eq="{{ e[0] }}" data-slot="{{ s }}" href="{{ url_for('index', date=day, eq=e[0], slot=s) }}#reserve">Free</a></td>
              {% endif %}
            {% endfor %}
          </tr>
          {% endfor %}
          </tbody>
        </table>
      </div>
    </section>

    <section class="card" id="reserve">
      <div class="bar"><h2>Reserve a slot</h2></div>
      <form method="post" action="/book" class="stack">
        <label>Student name
          <input name="student" placeholder="Enter your name" required>
        </label>
        <label>Equipment
          <select id="reserveEquip" name="equipment_id">
            {% for e in equipment %}
              <option value="{{ e[0] }}" {{ 'selected' if e[0] == sel_eq }}>{{ e[1] }}</option>
            {% endfor %}
          </select>
        </label>
        <label>Date
          <input id="reserveDate" type="date" name="date" value="{{ day }}" required>
        </label>
        <label>Time slot
          <select id="reserveSlot" name="time">
            {% for s in slots %}
              <option {{ 'selected' if s == sel_slot }}>{{ s }}</option>
            {% endfor %}
          </select>
        </label>
        <button type="submit">Reserve</button>
      </form>
    </section>
  </div>
  <script>
    const SLOTS = {{ slots | tojson }};
    const EQUIPMENT = {{ equipment | tojson }};
    const reserveDate = document.getElementById('reserveDate');
    const reserveEquip = document.getElementById('reserveEquip');
    const reserveSlot = document.getElementById('reserveSlot');
    const availDate = document.getElementById('availDate');
    const availBody = document.getElementById('availBody');

    function bindFreeLinks() {
      availBody.querySelectorAll('a.free').forEach(link => {
        link.addEventListener('click', (e) => {
          e.preventDefault();
          reserveEquip.value = link.dataset.eq;
          reserveSlot.value = link.dataset.slot;
          availBody.querySelectorAll('a.free.sel').forEach(el => el.classList.remove('sel'));
          link.classList.add('sel');
        });
      });
    }

    function esc(str) {
      return String(str).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
    }

    function renderGrid(day, takenList) {
      const taken = new Set(takenList.map(([id, s]) => `${id}|${s}`));
      const selEq = reserveEquip.value;
      const selSlot = reserveSlot.value;
      availDate.textContent = day;
      availBody.innerHTML = EQUIPMENT.map(([id, name]) => {
        const cells = SLOTS.map(s => {
          if (taken.has(`${id}|${s}`)) {
            return '<td class="busy">Booked</td>';
          }
          const sel = (String(id) === selEq && s === selSlot) ? ' sel' : '';
          return `<td><a class="free${sel}" data-eq="${id}" data-slot="${s}" href="/?date=${encodeURIComponent(day)}&eq=${id}&slot=${encodeURIComponent(s)}#reserve">Free</a></td>`;
        }).join('');
        return `<tr><td><strong>${esc(name)}</strong></td>${cells}</tr>`;
      }).join('');
      bindFreeLinks();
    }

    reserveDate.addEventListener('change', async () => {
      const day = reserveDate.value;
      if (!day) return;
      const res = await fetch(`/availability?date=${encodeURIComponent(day)}`);
      if (res.ok) {
        const data = await res.json();
        renderGrid(data.day, data.taken);
      }
    });

    bindFreeLinks();
  </script>
  {% endif %}

  {% if page == 'bookings' %}
  <section class="card">
    <div class="bar">
      <h2>All bookings</h2>
      <a href="/">+ New reservation</a>
    </div>
    <div class="scroll">
      <table>
        <tr><th>Equipment</th><th>Student</th><th>Date</th><th>Time</th></tr>
        {% for r in rows %}
          <tr>{% for c in r %}<td>{{ c }}</td>{% endfor %}</tr>
        {% else %}
          <tr><td colspan="4">No bookings yet. <a href="/">Reserve the first slot.</a></td></tr>
        {% endfor %}
      </table>
    </div>
  </section>
  {% endif %}
</main>
<footer>Lab Booking Service</footer>
</body>
</html>
"""


@app.route("/")
def index():
    day = request.args.get("date") or datetime.date.today().isoformat()
    sel_eq = request.args.get("eq", type=int)
    sel_slot = request.args.get("slot", "")

    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM equipment ORDER BY id")
    eq = cur.fetchall()
    cur.execute("SELECT equipment_id, slot_time FROM bookings WHERE slot_date = %s", (day,))
    taken = set(cur.fetchall())
    conn.close()

    return render_template_string(
        PAGE,
        page="book",
        equipment=eq,
        slots=SLOTS,
        taken=taken,
        day=day,
        sel_eq=sel_eq,
        sel_slot=sel_slot,
        error=request.args.get("error"),
    )


@app.route("/availability")
def availability():
    day = request.args.get("date") or datetime.date.today().isoformat()
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT equipment_id, slot_time FROM bookings WHERE slot_date = %s", (day,))
    taken = [[row[0], row[1]] for row in cur.fetchall()]
    conn.close()
    return jsonify({"day": day, "taken": taken})


@app.route("/book", methods=["POST"])
def book():
    conn = get_conn()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO bookings (equipment_id, student_name, slot_date, slot_time) "
            "VALUES (%s,%s,%s,%s)",
            (request.form["equipment_id"], request.form["student"],
             request.form["date"], request.form["time"]),
        )
        conn.commit()
    except psycopg2.errors.UniqueViolation:
        conn.rollback()
        conn.close()
        return redirect("/?error=This slot is already booked")
    conn.close()
    return redirect("/bookings")


@app.route("/bookings")
def bookings():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        """SELECT e.name, b.student_name, b.slot_date, b.slot_time
           FROM bookings b JOIN equipment e ON e.id = b.equipment_id
           ORDER BY b.slot_date, b.slot_time"""
    )
    rows = cur.fetchall()
    conn.close()
    return render_template_string(PAGE, page="bookings", rows=rows)


@app.route("/health")
def health():
    return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
