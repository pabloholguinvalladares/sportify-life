
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import sqlite3
import hashlib
from datetime import date, timedelta

# =========================================================
# CONFIGURACIÓN
# =========================================================

st.set_page_config(
    page_title="SPORTIFY LIFE",
    page_icon="💜",
    layout="wide",
    initial_sidebar_state="expanded"
)

DB = "sportify.db"

# =========================================================
# DISEÑO
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Outfit:wght@400;500;600;700;800&display=swap');

:root {
    --purple: #8976C7;
    --dark: #302B48;
    --muted: #89859A;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    color: var(--dark);
}

.stApp {
    background:
        radial-gradient(circle at 5% 0%, #F0ECFC 0, transparent 30%),
        radial-gradient(circle at 95% 10%, #E6F5EE 0, transparent 27%),
        #F8F8FC;
}

.block-container {
    max-width: 1500px;
    padding-top: 1.8rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    font-family: 'Outfit', sans-serif !important;
    color: #302B48 !important;
    letter-spacing: -.5px;
}

h1 { font-weight: 800 !important; }
h2 { font-weight: 700 !important; }
.subtitle { color: #89859A; font-size: .95rem; }

[data-testid="stSidebar"] {
    background: linear-gradient(160deg,#EAE5FA,#F4F1FC 48%,#E8F4EF);
    border-right: 1px solid #E5DFF2;
}

[data-testid="stSidebar"] .block-container {
    padding: 1rem;
}

.sidebar-brand {
    background: #FFFFFFD9;
    border: 1px solid white;
    border-radius: 20px;
    padding: 18px 15px;
    margin-bottom: 18px;
    box-shadow: 0 7px 22px #5144770C;
}

.sidebar-brand-name {
    font-family: Outfit;
    font-size: 1.55rem;
    font-weight: 800;
    color: #514477;
}

.sidebar-brand-name span { color: #927FCB; }

.sidebar-brand-subtitle {
    color: #918AA6;
    font-size: .7rem;
    margin-top: 5px;
    letter-spacing: 1px;
    font-weight: 700;
}

.sidebar-user {
    background: #FFFFFFB8;
    border: 1px solid white;
    border-radius: 16px;
    padding: 13px;
    margin: 15px 0;
}

.sidebar-section {
    color: #9289AC;
    font-size: .68rem;
    font-weight: 800;
    letter-spacing: 1.5px;
    margin: 18px 0 7px 5px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] > label {
    display: none;
}

[data-testid="stSidebar"] div[role="radiogroup"] {
    display: flex;
    flex-direction: column;
    gap: 7px;
}

[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: #FFFFFF90;
    border: 1px solid #FFFFFF;
    border-radius: 13px;
    padding: 9px 12px;
    margin: 0;
    transition: all .2s ease;
}

[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: white;
    transform: translateX(3px);
}

[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
    background: #DDD5F5;
    border-color: #CFC3EF;
    box-shadow: 0 4px 12px #7765BD18;
}

[data-testid="stSidebar"] div[role="radiogroup"] label p {
    color: #625B78;
    font-weight: 600;
    font-size: .86rem;
}

[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p {
    color: #514477;
    font-weight: 800;
}

[data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child {
    display: none;
}

.sidebar-premium {
    background: linear-gradient(135deg,#E2D9F8,#F8E8F1);
    border: 1px solid white;
    border-radius: 17px;
    padding: 15px;
    margin-top: 18px;
}

.sidebar-premium b { color: #594B80; }
.sidebar-premium p {
    color: #817795;
    font-size: .78rem;
    margin-bottom: 0;
}

.stButton > button, .stFormSubmitButton > button {
    background: linear-gradient(135deg,#9585D4,#7765BD);
    color: white;
    border: 0;
    border-radius: 13px;
    padding: .55rem 1.2rem;
    font-weight: 700;
    transition: all .2s ease;
}

.stButton > button:hover, .stFormSubmitButton > button:hover {
    transform: translateY(-2px);
    color: white;
    box-shadow: 0 7px 18px #8B7AC844;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 16px;
    border-radius: 17px;
    border: 1px solid #EEECF5;
    box-shadow: 0 5px 18px #37304A0A;
}

div[data-testid="stMetricValue"] {
    color: #38314F;
    font-family: Outfit;
    font-weight: 800;
}

.stProgress > div > div > div {
    background: linear-gradient(90deg,#A99ADD,#7DCEB0);
    border-radius: 20px;
}

.stProgress > div > div {
    background: #EEEAF7;
    border-radius: 20px;
}

div[data-testid="stExpander"] {
    background: white;
    border: 1px solid #EEEAF5;
    border-radius: 15px;
}

.stTabs [data-baseweb="tab"] {
    background: #F0EDF9;
    border-radius: 10px;
    padding: 9px 15px;
}

.stTabs [aria-selected="true"] {
    background: #DDD5F5 !important;
}

.soft-card {
    border-radius: 20px;
    padding: 20px;
    min-height: 145px;
    height: 100%;
    border: 1px solid white;
    box-shadow: 0 7px 22px #40365C0C;
}

.soft-card p {
    color: #77738A;
    font-size: .86rem;
}

.card-lavender { background: linear-gradient(140deg,#F0ECFC,#E6E0F8); }
.card-mint { background: linear-gradient(140deg,#EAF7F0,#DDF2E8); }
.card-blue { background: linear-gradient(140deg,#EDF5FD,#DFEDFC); }
.card-peach { background: linear-gradient(140deg,#FFF1E9,#FCE7DC); }
.card-pink { background: linear-gradient(140deg,#FCEEF5,#F7E3EF); }
.card-yellow { background: linear-gradient(140deg,#FCF7E8,#F9F1D9); }

.big-number {
    font-family: Outfit;
    font-size: 2rem;
    font-weight: 800;
    color: #38314F;
}

.section-intro {
    background: linear-gradient(120deg,#F0ECFC,#EAF7F0);
    border: 1px solid white;
    border-radius: 20px;
    padding: 20px 22px;
    margin: 10px 0 20px 0;
}

.section-intro p {
    color: #77738A;
    margin-bottom: 0;
}

.stAlert { border-radius: 14px; }

hr { border-color: #ECE9F3; }

</style>
""", unsafe_allow_html=True)


# =========================================================
# BASE DE DATOS
# =========================================================

def connect():
    return sqlite3.connect(DB, check_same_thread=False)


def query(sql, params=()):
    con = connect()
    try:
        return pd.read_sql_query(sql, con, params=params)
    finally:
        con.close()


def execute(sql, params=()):
    con = connect()
    try:
        cur = con.cursor()
        cur.execute(sql, params)
        con.commit()
    finally:
        con.close()


def init_db():
    con = connect()
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        password TEXT,
        role TEXT,
        created_at TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS workouts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        coach_id INTEGER,
        athlete_email TEXT,
        title TEXT,
        category TEXT,
        duration INTEGER,
        notes TEXT,
        created_at TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS completions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        workout_id INTEGER,
        athlete_email TEXT,
        completed_at TEXT,
        perceived_effort INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS wellness (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT,
        entry_date TEXT,
        sleep REAL,
        energy INTEGER,
        mood INTEGER,
        soreness INTEGER,
        notes TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS nutrition (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT,
        entry_date TEXT,
        meal TEXT,
        calories INTEGER,
        protein REAL,
        carbs REAL,
        fats REAL
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS coach_athletes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        coach_email TEXT,
        athlete_email TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS clubs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        owner_email TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS posts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT,
        content TEXT,
        created_at TEXT
    )
    """)

    con.commit()
    con.close()


def migrate_database():
    schemas = {
        "users": {
            "name": "TEXT", "email": "TEXT", "password": "TEXT",
            "role": "TEXT", "created_at": "TEXT"
        },
        "workouts": {
            "coach_id": "INTEGER", "athlete_email": "TEXT",
            "title": "TEXT", "category": "TEXT", "duration": "INTEGER",
            "notes": "TEXT", "created_at": "TEXT"
        },
        "completions": {
            "workout_id": "INTEGER", "athlete_email": "TEXT",
            "completed_at": "TEXT", "perceived_effort": "INTEGER"
        },
        "wellness": {
            "email": "TEXT", "entry_date": "TEXT", "sleep": "REAL",
            "energy": "INTEGER", "mood": "INTEGER",
            "soreness": "INTEGER", "notes": "TEXT",
            "water": "REAL", "steps": "INTEGER"
        },
        "nutrition": {
            "email": "TEXT", "entry_date": "TEXT", "meal": "TEXT",
            "calories": "INTEGER", "protein": "REAL",
            "carbs": "REAL", "fats": "REAL"
        },
        "coach_athletes": {
            "coach_email": "TEXT", "athlete_email": "TEXT"
        },
        "clubs": {"name": "TEXT", "owner_email": "TEXT"},
        "posts": {
            "email": "TEXT", "content": "TEXT", "created_at": "TEXT"
        }
    }

    con = connect()
    cur = con.cursor()

    try:
        for table, columns in schemas.items():
            cur.execute(f"PRAGMA table_info({table})")
            existing = [row[1] for row in cur.fetchall()]

            for column, column_type in columns.items():
                if column not in existing:
                    cur.execute(
                        f"ALTER TABLE {table} ADD COLUMN {column} {column_type}"
                    )

        con.commit()
    except sqlite3.Error:
        con.rollback()
        raise
    finally:
        con.close()


init_db()
migrate_database()


# =========================================================
# FUNCIONES VISUALES
# =========================================================

def header(title, subtitle=""):
    st.markdown(f"# {title}")
    if subtitle:
        st.markdown(
            f'<p class="subtitle">{subtitle}</p>',
            unsafe_allow_html=True
        )


def intro(title, description, emoji="✨"):
    st.markdown(f"""
    <div class="section-intro">
        <div style="font-size:1.6rem">{emoji}</div>
        <h3 style="margin:5px 0">{title}</h3>
        <p>{description}</p>
    </div>
    """, unsafe_allow_html=True)


def soft_card(title, value, description, color="lavender", emoji="✨"):
    st.markdown(f"""
    <div class="soft-card card-{color}">
        <div style="font-size:1.5rem">{emoji}</div>
        <p style="margin:9px 0 2px 0">{title}</p>
        <div class="big-number">{value}</div>
        <p style="margin-bottom:0">{description}</p>
    </div>
    """, unsafe_allow_html=True)


def chart_layout(fig, height=320):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(255,255,255,0)",
        plot_bgcolor="rgba(255,255,255,0)",
        font=dict(family="DM Sans", color="#77738A"),
        margin=dict(l=10, r=10, t=35, b=10),
        legend=dict(orientation="h", y=1.12),
        hovermode="x unified"
    )
    fig.update_xaxes(showgrid=False, linecolor="#ECE9F3")
    fig.update_yaxes(showgrid=True, gridcolor="#F0EEF5", zeroline=False)
    return fig


def progress_ring(value, label, color="#9585D4"):
    value = max(0, min(100, value))

    fig = go.Figure(go.Pie(
        values=[value, 100-value],
        hole=.78,
        marker=dict(colors=[color, "#EEEAF5"]),
        textinfo="none",
        sort=False,
        direction="clockwise",
        showlegend=False
    ))

    fig.update_layout(
        height=190,
        margin=dict(l=5, r=5, t=5, b=5),
        paper_bgcolor="rgba(255,255,255,0)",
        annotations=[dict(
            text=f"<b>{value}%</b><br><span style='font-size:11px'>{label}</span>",
            x=.5, y=.5,
            font=dict(size=23, color="#38314F"),
            showarrow=False
        )]
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displayModeBar": False}
    )


def empty_message(message):
    st.info(message)


# =========================================================
# AUTENTICACIÓN
# =========================================================

def password_hash(password):
    return hashlib.sha256(password.encode()).hexdigest()


def register(name, email, password, role):
    try:
        execute("""
        INSERT INTO users (name, email, password, role, created_at)
        VALUES (?, ?, ?, ?, ?)
        """, (
            name.strip(), email.lower().strip(),
            password_hash(password), role, str(date.today())
        ))
        return True
    except sqlite3.IntegrityError:
        return False


def login(email, password):
    df = query("""
        SELECT * FROM users WHERE email=? AND password=?
    """, (email.lower().strip(), password_hash(password)))

    if not df.empty:
        u = df.iloc[0]
        st.session_state.user = {
            "id": int(u["id"]),
            "name": u["name"],
            "email": u["email"],
            "role": u["role"]
        }
        return True
    return False


def auth_screen():
    st.markdown("<br><br>", unsafe_allow_html=True)
    left, right = st.columns([1.1, 1])

    with left:
        st.markdown("""
        <div style="padding:35px 20px 20px 10px">
            <div style="font-family:Outfit;font-size:2.7rem;font-weight:800;color:#514477">
                SPORTIFY <span style="color:#8C7ACB">LIFE.</span>
            </div>
            <h1>Tu rendimiento.<br>Tu bienestar.<br>Tu evolución.</h1>
            <p style="font-size:1.1rem;color:#89859A">
                Una nueva forma de entrenar, analizar y cuidar de tu rendimiento.
            </p>
        </div>
        """, unsafe_allow_html=True)

        soft_card(
            "SPORTIFY LIFE", "Performance + Wellness",
            "Entrena con inteligencia. Evoluciona cada día.",
            "lavender", "💜"
        )

    with right:
        intro("Bienvenido/a", "Accede a tu espacio deportivo.", "👋")

        tab1, tab2 = st.tabs(["Iniciar sesión", "Crear cuenta"])

        with tab1:
            email = st.text_input("Correo electrónico", key="login_email")
            password = st.text_input(
                "Contraseña", type="password", key="login_password"
            )

            if st.button("Entrar en SPORTIFY LIFE", use_container_width=True):
                if login(email, password):
                    st.rerun()
                else:
                    st.error("Correo o contraseña incorrectos.")

        with tab2:
            name = st.text_input("Nombre completo", key="reg_name")
            email2 = st.text_input("Correo electrónico", key="reg_email")
            password2 = st.text_input(
                "Contraseña", type="password", key="reg_password"
            )
            role = st.selectbox(
                "Tipo de cuenta",
                ["Deportista", "Entrenador", "Responsable de club"]
            )

            if st.button("Crear mi cuenta", use_container_width=True):
                if not name or not email2 or not password2:
                    st.warning("Completa todos los campos.")
                elif len(password2) < 6:
                    st.warning("La contraseña debe tener al menos 6 caracteres.")
                elif register(name, email2, password2, role):
                    st.success("Cuenta creada. Ya puedes iniciar sesión.")
                else:
                    st.error("Ese correo ya está registrado.")


# =========================================================
# SESIÓN
# =========================================================

if "user" not in st.session_state:
    st.session_state.user = None

if not st.session_state.user:
    auth_screen()
    st.stop()

user = st.session_state.user
email = user["email"]
name = user["name"]
role = user["role"]


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <div class="sidebar-brand-name">SPORTIFY <span>LIFE.</span></div>
        <div class="sidebar-brand-subtitle">YOUR PERFORMANCE SPACE</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="sidebar-user">
        <b>👋 Hola, {name.split()[0]}</b>
        <div style="color:#89839E;font-size:.76rem;margin-top:4px">{role}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sidebar-section">PRINCIPAL</div>', unsafe_allow_html=True)
    main_pages = ["🏠  Inicio", "🏋️  Entrenamientos", "📅  Planificación"]

    st.markdown('<div class="sidebar-section">RENDIMIENTO Y SALUD</div>', unsafe_allow_html=True)
    health_pages = ["📊  Analítica", "💚  Wellness", "🥑  Nutrición"]

    st.markdown('<div class="sidebar-section">TU COMUNIDAD</div>', unsafe_allow_html=True)
    community_pages = ["👥  Comunidad", "👤  Mi perfil"]

    management_pages = []

    if role in ["Entrenador", "Responsable de club"]:
        st.markdown('<div class="sidebar-section">GESTIÓN PROFESIONAL</div>', unsafe_allow_html=True)
        management_pages.append("🎯  Gestión deportiva")

    if role == "Responsable de club":
        management_pages.append("🏢  Mi club")

    st.markdown('<div class="sidebar-section">SPORTIFY</div>', unsafe_allow_html=True)

    pages = main_pages + health_pages + community_pages + management_pages + ["⭐  Premium"]

    page = st.radio(
        "Navegación", pages,
        key="sportify_navigation",
        label_visibility="collapsed"
    )

    st.markdown("""
    <div class="sidebar-premium">
        <b>✨ SPORTIFY PREMIUM</b>
        <p>Descubre nuevas herramientas para llevar tu rendimiento más lejos.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("↪ Cerrar sesión", use_container_width=True):
        st.session_state.user = None
        st.rerun()


# =========================================================
# DATOS
# =========================================================

workouts = query("""
    SELECT * FROM workouts
    WHERE athlete_email=?
    ORDER BY id DESC
""", (email,))

completed = query("""
    SELECT * FROM completions
    WHERE athlete_email=?
    ORDER BY completed_at DESC
""", (email,))

wellness_data = query("""
    SELECT * FROM wellness
    WHERE email=?
    ORDER BY entry_date DESC, id DESC
""", (email,))

nutrition_data = query("""
    SELECT * FROM nutrition
    WHERE email=?
    ORDER BY entry_date DESC, id DESC
""", (email,))


# =========================================================
# INICIO
# =========================================================

if page == "🏠  Inicio":
    header(f"¡Hola, {name.split()[0]}! 👋", "Tu espacio personal de rendimiento y bienestar.")

    intro("Tu resumen de hoy", "Un vistazo rápido a tu actividad y tus hábitos.", "✨")

    total_workouts = len(completed)
    total_assigned = len(workouts)

    avg_sleep = round(wellness_data["sleep"].head(7).mean(), 1) if not wellness_data.empty else 0
    avg_energy = round(wellness_data["energy"].head(7).mean(), 1) if not wellness_data.empty else 0
    avg_mood = round(wellness_data["mood"].head(7).mean(), 1) if not wellness_data.empty else 0

    cols = st.columns(4)
    cards = [
        ("Entrenamientos", total_workouts, "Sesiones completadas", "lavender", "🏋️"),
        ("Pendientes", total_assigned, "Sesiones asignadas", "blue", "📅"),
        ("Sueño medio", f"{avg_sleep} h", "Últimos registros", "mint", "🌙"),
        ("Energía media", f"{avg_energy}/10", "Últimos registros", "peach", "⚡")
    ]

    for col, card in zip(cols, cards):
        with col:
            soft_card(*card)

    st.markdown("### Tu actividad semanal")
    col1, col2 = st.columns([1.6, 1])

    with col1:
        days = [date.today() - timedelta(days=i) for i in range(6, -1, -1)]
        activity = []

        for d in days:
            count = 0
            if not completed.empty:
                count = len(completed[
                    completed["completed_at"].astype(str).str.startswith(str(d))
                ])
            activity.append({"Día": d.strftime("%a"), "Sesiones": count})

        fig = px.bar(
            pd.DataFrame(activity),
            x="Día", y="Sesiones",
            color="Sesiones",
            color_continuous_scale=["#EAE5FA", "#8F7BCB"],
            text="Sesiones"
        )
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(chart_layout(fig), use_container_width=True)

    with col2:
        st.markdown("#### Objetivo semanal")
        progress_ring(min(total_workouts / 5 * 100, 100), "Objetivo")
        st.caption("Objetivo orientativo: 5 sesiones semanales.")

    st.markdown("### Tu bienestar")
    a, b, c = st.columns(3)

    with a:
        soft_card("Sueño", f"{avg_sleep} h", "Promedio registrado", "blue", "🌙")
    with b:
        soft_card("Energía", f"{avg_energy}/10", "Nivel de energía", "mint", "⚡")
    with c:
        soft_card("Estado de ánimo", f"{avg_mood}/10", "Últimos registros", "pink", "😊")

    st.markdown("### Próximos entrenamientos")
    if workouts.empty:
        empty_message("Todavía no tienes entrenamientos asignados.")
    else:
        for _, w in workouts.head(3).iterrows():
            with st.container(border=True):
                a, b, c = st.columns([2, 1, 1])
                a.markdown(f"**🏋️ {w['title']}**")
                a.caption(w["category"])
                b.write(f"⏱️ {w['duration']} min")
                c.write("📌 Asignado")


# =========================================================
# ENTRENAMIENTOS
# =========================================================

elif page == "🏋️  Entrenamientos":
    header("Entrenamientos 🏋️", "Organiza tus sesiones y registra tu evolución.")
    intro("Tu espacio de entrenamiento", "Consulta tus sesiones o registra una nueva actividad.", "🔥")

    tab1, tab2 = st.tabs(["📋 Mis entrenamientos", "➕ Registrar sesión"])

    with tab1:
        if workouts.empty:
            empty_message("Aún no tienes sesiones asignadas.")
        else:
            for _, w in workouts.iterrows():
                with st.expander(f"🏋️ {w['title']} · {w['duration']} min"):
                    st.write(f"**Categoría:** {w['category']}")
                    st.write(w["notes"] or "Sin indicaciones adicionales.")

                    already_done = not completed[
                        completed["workout_id"] == w["id"]
                    ].empty if not completed.empty else False

                    if already_done:
                        st.success("Esta sesión ya aparece como completada.")
                    elif st.button("Completar entrenamiento", key=f"complete_{w['id']}"):
                        execute("""
                        INSERT INTO completions
                        (workout_id, athlete_email, completed_at, perceived_effort)
                        VALUES (?, ?, ?, ?)
                        """, (int(w["id"]), email, str(date.today()), 7))
                        st.success("¡Entrenamiento completado!")
                        st.rerun()

    with tab2:
        with st.form("personal_workout"):
            title = st.text_input("Nombre del entrenamiento")
            category = st.selectbox(
                "Tipo de entrenamiento",
                ["Fuerza", "Resistencia", "Velocidad", "Movilidad",
                 "Técnica", "Recuperación", "Otro"]
            )
            duration = st.number_input("Duración (minutos)", 1, 300, 45)
            effort = st.slider("Esfuerzo percibido", 1, 10, 7)
            notes = st.text_area("Notas")
            submitted = st.form_submit_button("Guardar sesión")

            if submitted:
                if title.strip():
                    execute("""
                    INSERT INTO workouts
                    (coach_id, athlete_email, title, category, duration, notes, created_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                    """, (user["id"], email, title, category, duration, notes, str(date.today())))

                    new_id = query("SELECT MAX(id) AS id FROM workouts").iloc[0]["id"]

                    execute("""
                    INSERT INTO completions
                    (workout_id, athlete_email, completed_at, perceived_effort)
                    VALUES (?, ?, ?, ?)
                    """, (int(new_id), email, str(date.today()), effort))

                    st.success("¡Sesión guardada!")
                    st.rerun()
                else:
                    st.warning("Escribe un nombre para la sesión.")


# =========================================================
# PLANIFICACIÓN
# =========================================================

elif page == "📅  Planificación":
    header("Planificación 📅", "Visualiza tu semana y organiza tus entrenamientos.")
    intro("Organiza tu semana", "Planifica tus sesiones, descansos y actividades.", "🗓️")

    selected_day = st.date_input("Consulta un día", value=date.today())

    week_days = [date.today() + timedelta(days=i) for i in range(7)]
    cols = st.columns(7)

    for i, d in enumerate(week_days):
        with cols[i]:
            selected = d == selected_day
            color = "lavender" if selected else "blue"
            st.markdown(f"""
            <div class="soft-card card-{color}" style="padding:12px 5px;text-align:center;min-height:90px">
                <div style="font-size:.75rem;color:#89859A">{d.strftime('%a').upper()}</div>
                <div style="font-size:1.45rem;font-weight:800">{d.day}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("### Añadir una actividad")

    with st.form("planning_form"):
        activity = st.text_input("Nombre de la actividad")
        day = st.date_input("Fecha de la actividad", value=date.today())
        activity_type = st.selectbox(
            "Tipo",
            ["Entrenamiento", "Descanso", "Competición", "Movilidad", "Recuperación"]
        )
        details = st.text_input("Descripción")
        save = st.form_submit_button("Guardar planificación")

        if save:
            if activity.strip():
                execute("""
                INSERT INTO workouts
                (coach_id, athlete_email, title, category, duration, notes, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (user["id"], email, activity, activity_type, 0, details, str(day)))
                st.success("Actividad guardada.")
                st.rerun()
            else:
                st.warning("Escribe el nombre de la actividad.")

    st.markdown("### Agenda de actividades")

    if workouts.empty:
        empty_message("Todavía no hay actividades.")
    else:
        agenda = workouts.copy()
        agenda["created_at"] = agenda["created_at"].astype(str)
        agenda = agenda.sort_values("created_at")

        for _, w in agenda.iterrows():
            with st.container(border=True):
                a, b = st.columns([3, 1])
                a.markdown(f"**{w['title']}**")
                a.caption(f"{w['category']} · {w['notes'] or 'Sin descripción'}")
                b.write(f"📅 {w['created_at']}")


# =========================================================
# ANALÍTICA
# =========================================================

elif page == "📊  Analítica":
    header("Analítica deportiva 📊", "Convierte tus datos en información para mejorar.")
    intro("Tu evolución", "Consulta tus estadísticas y descubre tus tendencias.", "📈")

    total = len(completed)
    total_minutes = int(workouts["duration"].sum()) if not workouts.empty else 0

    a, b, c = st.columns(3)
    with a:
        soft_card("Sesiones completadas", total, "Total registrado", "lavender", "🏆")
    with b:
        soft_card("Minutos planificados", total_minutes, "Duración de sesiones", "mint", "⏱️")
    with c:
        soft_card("Registros wellness", len(wellness_data), "Datos de bienestar", "peach", "💚")

    st.markdown("### Evolución de actividad")

    if not completed.empty:
        comp = completed.copy()
        comp["Fecha"] = pd.to_datetime(comp["completed_at"])
        daily = comp.groupby("Fecha").size().reset_index(name="Sesiones")

        fig = px.line(daily, x="Fecha", y="Sesiones", markers=True)
        fig.update_traces(
            line=dict(color="#8F7BCB", width=4),
            marker=dict(size=10)
        )
        st.plotly_chart(chart_layout(fig), use_container_width=True)
    else:
        empty_message("Completa entrenamientos para ver tu evolución.")

    st.markdown("### Distribución de entrenamientos")

    if not workouts.empty:
        cat = workouts.groupby("category").size().reset_index(name="Sesiones")
        fig = px.pie(
            cat, names="category", values="Sesiones", hole=.62,
            color_discrete_sequence=[
                "#A99ADD", "#8ED1B3", "#9FC8EC",
                "#F2B99C", "#E6AFCB", "#EBD58B"
            ]
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        empty_message("Aún no hay datos suficientes para esta gráfica.")

    if not wellness_data.empty:
        st.markdown("### Relación entre sueño y energía")
        fig = px.scatter(
            wellness_data,
            x="sleep", y="energy",
            size="mood", color="mood",
            color_continuous_scale=["#E9DDF7", "#8BCDB0"],
            hover_data=["entry_date"]
        )
        st.plotly_chart(chart_layout(fig), use_container_width=True)


# =========================================================
# WELLNESS
# =========================================================

elif page == "💚  Wellness":
    header("Wellness & Recovery 💚", "Cuida tu descanso, energía y recuperación.")
    intro("Tu bienestar importa", "Registra tus hábitos diarios y observa cómo evolucionan.", "🌿")

    today_wellness = wellness_data[
        wellness_data["entry_date"] == str(date.today())
    ] if not wellness_data.empty else pd.DataFrame()

    tab1, tab2 = st.tabs(["✨ Mi día", "📈 Mi evolución"])

    with tab1:
        st.markdown("### Registra cómo te encuentras")

        with st.form("wellness_form"):
            col1, col2 = st.columns(2)

            with col1:
                sleep = st.number_input(
                    "🌙 Horas de sueño", 0.0, 24.0, 8.0, step=0.5
                )
                energy = st.slider("⚡ Nivel de energía", 1, 10, 7)
                mood = st.slider("😊 Estado de ánimo", 1, 10, 7)

            with col2:
                soreness = st.slider("💪 Dolor muscular", 1, 10, 3)
                water = st.number_input(
                    "💧 Agua consumida (litros)", 0.0, 10.0, 1.5, step=0.25
                )
                steps = st.number_input(
                    "👟 Pasos realizados", 0, 100000, 5000, step=500
                )

            notes = st.text_area("📝 Notas personales")
            save = st.form_submit_button("Guardar mi día 💜")

            if save:
                execute("""
                INSERT INTO wellness
                (email, entry_date, sleep, energy, mood, soreness, notes, water, steps)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    email, str(date.today()), sleep,
                    energy, mood, soreness, notes, water, steps
                ))
                st.success("¡Tu registro de bienestar está guardado!")
                st.rerun()

        st.markdown("### Tu panel de bienestar")

        if not wellness_data.empty:
            latest = wellness_data.iloc[0]
            a, b, c, d = st.columns(4)

            with a:
                soft_card("Sueño", f"{latest['sleep']} h", "Último registro", "blue", "🌙")
            with b:
                soft_card("Agua", f"{latest['water'] or 0} L", "Último registro", "mint", "💧")
            with c:
                soft_card("Pasos", f"{int(latest['steps'] or 0):,}", "Último registro", "peach", "👟")
            with d:
                soft_card("Energía", f"{latest['energy']}/10", "Último registro", "lavender", "⚡")

            st.markdown("#### Objetivos diarios orientativos")

            p1, p2, p3 = st.columns(3)

            with p1:
                st.write("💧 Hidratación")
                st.progress(min(float(latest["water"] or 0) / 2.0, 1.0))
                st.caption(f"{latest['water'] or 0} / 2 litros")

            with p2:
                st.write("👟 Actividad")
                st.progress(min(int(latest["steps"] or 0) / 10000, 1.0))
                st.caption(f"{int(latest['steps'] or 0):,} / 10.000 pasos")

            with p3:
                st.write("🌙 Descanso")
                st.progress(min(float(latest["sleep"]) / 8.0, 1.0))
                st.caption(f"{latest['sleep']} / 8 horas")

            st.caption("Los objetivos son orientativos y pueden variar según cada persona.")
        else:
            empty_message("Registra tu primer día para activar tu panel de bienestar.")

    with tab2:
        if not wellness_data.empty:
            history = wellness_data.sort_values("entry_date")

            st.markdown("### Evolución de tus hábitos")

            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=history["entry_date"], y=history["energy"],
                name="Energía", mode="lines+markers",
                line=dict(color="#8BCDB0", width=3)
            ))
            fig.add_trace(go.Scatter(
                x=history["entry_date"], y=history["mood"],
                name="Ánimo", mode="lines+markers",
                line=dict(color="#A99ADD", width=3)
            ))
            fig.add_trace(go.Scatter(
                x=history["entry_date"], y=history["soreness"],
                name="Dolor muscular", mode="lines+markers",
                line=dict(color="#F0AD91", width=3)
            ))
            st.plotly_chart(chart_layout(fig), use_container_width=True)

            st.markdown("### Historial de registros")
            st.dataframe(
                history[[
                    "entry_date", "sleep", "energy", "mood",
                    "soreness", "water", "steps"
                ]],
                use_container_width=True,
                hide_index=True
            )
        else:
            empty_message("Todavía no hay datos para mostrar.")


# =========================================================
# NUTRICIÓN
# =========================================================

elif page == "🥑  Nutrición":
    header("Nutrición 🥑", "Alimenta tu rendimiento y sigue tus hábitos.")
    intro("Tu alimentación diaria", "Registra tus comidas y consulta tus objetivos nutricionales.", "🍓")

    with st.expander("🎯 Personalizar mis objetivos diarios", expanded=False):
        col1, col2, col3 = st.columns(3)
        with col1:
            goal_cal = st.number_input("Objetivo de calorías", 500, 6000, 2200, step=100)
        with col2:
            goal_protein = st.number_input("Objetivo de proteína (g)", 20, 400, 120)
        with col3:
            goal_water = st.number_input("Objetivo de agua (L)", 0.5, 8.0, 2.0, step=0.25)

    tab1, tab2 = st.tabs(["🍽️ Diario nutricional", "📚 Historial"])

    with tab1:
        with st.form("nutrition_form"):
            st.markdown("### Añadir una comida")

            meal = st.selectbox(
                "¿Qué comida has realizado?",
                ["Desayuno", "Media mañana", "Comida", "Merienda", "Cena", "Otro"]
            )

            a, b = st.columns(2)

            with a:
                calories = st.number_input("🔥 Calorías (kcal)", 0, 5000, 500)
                protein = st.number_input("🥚 Proteínas (g)", 0.0, 500.0, 25.0)

            with b:
                carbs = st.number_input("🍞 Carbohidratos (g)", 0.0, 800.0, 60.0)
                fats = st.number_input("🥑 Grasas (g)", 0.0, 300.0, 15.0)

            save = st.form_submit_button("Guardar comida 💜")

            if save:
                execute("""
                INSERT INTO nutrition
                (email, entry_date, meal, calories, protein, carbs, fats)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (email, str(date.today()), meal, calories, protein, carbs, fats))
                st.success("¡Comida registrada!")
                st.rerun()

        today_nutrition = (
            nutrition_data[nutrition_data["entry_date"] == str(date.today())]
            if not nutrition_data.empty else pd.DataFrame()
        )

        st.markdown("### Resumen de hoy")

        if not today_nutrition.empty:
            total_cal = int(today_nutrition["calories"].sum())
            total_pro = round(today_nutrition["protein"].sum(), 1)
            total_carbs = round(today_nutrition["carbs"].sum(), 1)
            total_fats = round(today_nutrition["fats"].sum(), 1)

            a, b, c, d = st.columns(4)

            with a:
                soft_card("Calorías", total_cal, "kcal registradas", "peach", "🔥")
            with b:
                soft_card("Proteínas", total_pro, "gramos", "lavender", "🥚")
            with c:
                soft_card("Carbohidratos", total_carbs, "gramos", "blue", "🍞")
            with d:
                soft_card("Grasas", total_fats, "gramos", "mint", "🥑")

            st.markdown("### Progreso hacia tus objetivos")

            p1, p2 = st.columns(2)

            with p1:
                st.write("🔥 Calorías")
                st.progress(min(total_cal / goal_cal, 1.0))
                st.caption(f"{total_cal} / {goal_cal} kcal")

                st.write("🥚 Proteínas")
                st.progress(min(total_pro / goal_protein, 1.0))
                st.caption(f"{total_pro} / {goal_protein} g")

            with p2:
                fig = px.pie(
                    values=[total_pro, total_carbs, total_fats],
                    names=["Proteínas", "Carbohidratos", "Grasas"],
                    hole=.62,
                    color_discrete_sequence=["#A99ADD", "#9FC8EC", "#8BCDB0"]
                )
                fig.update_layout(height=260, margin=dict(t=10, b=10))
                st.plotly_chart(fig, use_container_width=True)

            st.markdown("### Comidas registradas")

            for _, row in today_nutrition.iterrows():
                with st.container(border=True):
                    a, b, c = st.columns([2, 1, 1])
                    a.markdown(f"**🍽️ {row['meal']}**")
                    a.caption(f"{row['calories']} kcal")
                    b.write(f"Proteína: {row['protein']} g")
                    c.write(f"Carbos: {row['carbs']} g")
        else:
            empty_message("Todavía no has registrado comidas hoy. ¡Añade la primera!")

    with tab2:
        if not nutrition_data.empty:
            st.markdown("### Tu historial nutricional")
            st.dataframe(
                nutrition_data[[
                    "entry_date", "meal", "calories",
                    "protein", "carbs", "fats"
                ]],
                use_container_width=True,
                hide_index=True
            )

            daily_cal = nutrition_data.groupby("entry_date")["calories"].sum().reset_index()
            fig = px.bar(
                daily_cal, x="entry_date", y="calories",
                labels={"entry_date": "Fecha", "calories": "Calorías"},
                color_discrete_sequence=["#A99ADD"]
            )
            st.plotly_chart(chart_layout(fig), use_container_width=True)
        else:
            empty_message("Todavía no tienes comidas registradas.")


# =========================================================
# COMUNIDAD
# =========================================================

elif page == "👥  Comunidad":
    header("Comunidad SPORTIFY 👥", "Comparte tus avances y conecta con otros deportistas.")
    intro("Un espacio para compartir", "Motívate, cuenta tus logros y celebra el progreso de los demás.", "🤝")

    with st.form("post_form"):
        content = st.text_area("¿Qué quieres compartir hoy?")
        post = st.form_submit_button("Publicar ✨")

        if post:
            if content.strip():
                execute("""
                INSERT INTO posts (email, content, created_at)
                VALUES (?, ?, ?)
                """, (email, content, str(date.today())))
                st.success("Publicación creada.")
                st.rerun()
            else:
                st.warning("Escribe algo antes de publicar.")

    st.markdown("### Últimas publicaciones")

    posts = query("""
        SELECT * FROM posts
        ORDER BY id DESC
        LIMIT 50
    """)

    if posts.empty:
        empty_message("Todavía no hay publicaciones.")
    else:
        for _, p in posts.iterrows():
            with st.container(border=True):
                st.markdown(f"**💜 {p['email']}**")
                st.caption(p["created_at"])
                st.write(p["content"])


# =========================================================
# PERFIL
# =========================================================

elif page == "👤  Mi perfil":
    header("Mi perfil 👤", "Tu espacio personal dentro de SPORTIFY LIFE.")

    intro(
        f"¡Hola, {name.split()[0]}!",
        "Aquí puedes consultar tu información y tu actividad.",
        "👤"
    )

    st.markdown("### Información de cuenta")

    a, b = st.columns(2)

    with a:
        st.text_input("Nombre", value=name, disabled=True)
        st.text_input("Correo electrónico", value=email, disabled=True)

    with b:
        st.text_input("Tipo de cuenta", value=role, disabled=True)
        st.text_input("Plataforma", value="SPORTIFY LIFE", disabled=True)

    st.markdown("### Tu actividad")

    a, b, c = st.columns(3)

    with a:
        soft_card("Sesiones", len(completed), "Completadas", "lavender", "🏋️")
    with b:
        soft_card("Wellness", len(wellness_data), "Registros", "mint", "💚")
    with c:
        soft_card("Comidas", len(nutrition_data), "Registradas", "peach", "🥑")


# =========================================================
# GESTIÓN DEPORTIVA
# =========================================================

elif page == "🎯  Gestión deportiva":
    header("Gestión deportiva 🎯", "Herramientas para entrenadores y responsables deportivos.")

    if role == "Entrenador":
        tab1, tab2, tab3 = st.tabs([
            "Mis deportistas", "Asignar entrenamiento", "Crear entrenamiento"
        ])

        with tab1:
            athletes = query("""
                SELECT athlete_email FROM coach_athletes WHERE coach_email=?
            """, (email,))

            if athletes.empty:
                empty_message("Todavía no tienes deportistas vinculados.")
            else:
                for _, a in athletes.iterrows():
                    st.write("👤", a["athlete_email"])

        with tab2:
            athlete_list = query("""
                SELECT athlete_email FROM coach_athletes WHERE coach_email=?
            """, (email,))

            if athlete_list.empty:
                st.info("Primero vincula un deportista.")
            else:
                selected_athlete = st.selectbox(
                    "Deportista", athlete_list["athlete_email"].tolist()
                )

                with st.form("assign_form"):
                    title = st.text_input("Nombre del entrenamiento")
                    category = st.selectbox(
                        "Categoría",
                        ["Fuerza", "Resistencia", "Velocidad", "Técnica", "Movilidad"]
                    )
                    duration = st.number_input("Duración (minutos)", 1, 300, 45)
                    notes = st.text_area("Ejercicios e indicaciones")
                    save = st.form_submit_button("Asignar entrenamiento")

                    if save:
                        if title.strip():
                            execute("""
                            INSERT INTO workouts
                            (coach_id, athlete_email, title, category, duration, notes, created_at)
                            VALUES (?, ?, ?, ?, ?, ?, ?)
                            """, (
                                user["id"], selected_athlete, title,
                                category, duration, notes, str(date.today())
                            ))
                            st.success("Entrenamiento asignado.")
                        else:
                            st.warning("Escribe un nombre.")

        with tab3:
            with st.form("create_template"):
                title = st.text_input("Nombre de la sesión")
                category = st.selectbox(
                    "Tipo de sesión",
                    ["Fuerza", "Resistencia", "Velocidad", "Técnica",
                     "Movilidad", "Recuperación"]
                )
                duration = st.number_input("Duración", 1, 300, 45)
                notes = st.text_area("Descripción y ejercicios")
                save = st.form_submit_button("Guardar entrenamiento")

                if save:
                    if title.strip():
                        execute("""
                        INSERT INTO workouts
                        (coach_id, athlete_email, title, category, duration, notes, created_at)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                        """, (
                            user["id"], email, title,
                            category, duration, notes, str(date.today())
                        ))
                        st.success("Entrenamiento creado.")
                    else:
                        st.warning("Escribe un nombre.")

    elif role == "Responsable de club":
        st.markdown("### Gestionar deportistas")

        with st.form("club_link"):
            athlete_email = st.text_input("Correo del deportista")
            save = st.form_submit_button("Vincular deportista")

            if save:
                athlete = query("""
                    SELECT * FROM users WHERE email=? AND role='Deportista'
                """, (athlete_email.lower().strip(),))

                if athlete.empty:
                    st.error("No se encuentra ese deportista.")
                else:
                    existing = query("""
                        SELECT * FROM coach_athletes
                        WHERE coach_email=? AND athlete_email=?
                    """, (email, athlete_email.lower().strip()))

                    if existing.empty:
                        execute("""
                        INSERT INTO coach_athletes (coach_email, athlete_email)
                        VALUES (?, ?)
                        """, (email, athlete_email.lower().strip()))
                        st.success("Deportista vinculado.")
                    else:
                        st.info("Ese deportista ya está vinculado.")

        st.markdown("### Crear un entrenamiento")

        with st.form("club_workout"):
            athlete_email2 = st.text_input("Correo del deportista")
            title = st.text_input("Nombre del entrenamiento")
            category = st.selectbox(
                "Categoría",
                ["Fuerza", "Resistencia", "Velocidad", "Técnica", "Movilidad"]
            )
            duration = st.number_input("Duración", 1, 300, 45)
            notes = st.text_area("Indicaciones")
            save = st.form_submit_button("Asignar sesión")

            if save:
                athlete = query("""
                    SELECT * FROM users WHERE email=?
                """, (athlete_email2.lower().strip(),))

                if athlete.empty:
                    st.error("No existe ese usuario.")
                elif title.strip():
                    execute("""
                    INSERT INTO workouts
                    (coach_id, athlete_email, title, category, duration, notes, created_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                    """, (
                        user["id"], athlete_email2.lower().strip(),
                        title, category, duration, notes, str(date.today())
                    ))
                    st.success("Entrenamiento asignado.")
                else:
                    st.warning("Escribe un nombre.")


# =========================================================
# MI CLUB
# =========================================================

elif page == "🏢  Mi club":
    header("Mi club 🏢", "Organiza tu estructura deportiva.")
    intro("Tu organización", "Crea y consulta los clubes asociados a tu cuenta.", "🏟️")

    with st.form("club_form"):
        club_name = st.text_input("Nombre del club")
        save = st.form_submit_button("Crear club")

        if save:
            if club_name.strip():
                execute("""
                INSERT INTO clubs (name, owner_email)
                VALUES (?, ?)
                """, (club_name, email))
                st.success("Club creado.")
                st.rerun()
            else:
                st.warning("Escribe el nombre del club.")

    clubs = query("""
        SELECT * FROM clubs WHERE owner_email=?
    """, (email,))

    st.markdown("### Mis clubes")

    if clubs.empty:
        empty_message("Todavía no has creado ningún club.")
    else:
        for _, club in clubs.iterrows():
            with st.container(border=True):
                st.markdown(f"### 🏢 {club['name']}")
                st.caption(f"Club ID: {club['id']}")


# =========================================================
# PREMIUM
# =========================================================

elif page == "⭐  Premium":
    header("SPORTIFY PREMIUM ⭐", "Lleva tu experiencia deportiva al siguiente nivel.")

    st.markdown("""
    <div class="soft-card card-lavender">
        <div style="font-size:2.3rem">💜</div>
        <h1>SPORTIFY PREMIUM</h1>
        <p>Más análisis. Más personalización. Más rendimiento.</p>
        <div class="big-number">PREMIUM</div>
        <p>Tu siguiente nivel empieza aquí.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Funcionalidades previstas")

    a, b, c = st.columns(3)

    with a:
        soft_card("Analítica avanzada", "∞", "Informes y evolución detallada", "blue", "📊")
    with b:
        soft_card("Wearables", "24/7", "Conexión con dispositivos deportivos", "mint", "⌚")
    with c:
        soft_card("Planes personalizados", "AI", "Herramientas inteligentes de planificación", "peach", "🧠")

    st.info(
        "Esta sección es una demostración visual. "
        "Todavía no procesa pagos ni activa suscripciones reales."
    )


# =========================================================
# PIE DE PÁGINA
# =========================================================

st.markdown("---")

st.markdown("""
<div style="text-align:center;color:#A09BAF;font-size:.8rem">
    SPORTIFY LIFE · Train smart. Live better. 💜
</div>
""", unsafe_allow_html=True)
