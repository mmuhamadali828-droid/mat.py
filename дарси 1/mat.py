from flask import Flask, render_template_string
from urllib.parse import quote

app = Flask(__name__)

WHATSAPP = "992104143449"


# =========================================================
# МАЪЛУМОТИ МОШИНҲО
# =========================================================

cars = [
    {
        "name": "BMW M5",
        "price": 15,
        "image": "https://images.unsplash.com/photo-1555215695-3004980ad54e?auto=format&fit=crop&w=900&q=85"
    },
    {
        "name": "BMW M4",
        "price": 15,
        "image": "https://images.unsplash.com/photo-1542282088-72c9c27ed0cd?auto=format&fit=crop&w=900&q=85"
    },
    {
        "name": "BMW M2",
        "price": 15,
        "image": "https://images.unsplash.com/photo-1525609004556-c46c7d6cf023?auto=format&fit=crop&w=900&q=85"
    },
    {
        "name": "BMW M3",
        "price": 10,
        "image": "https://images.unsplash.com/photo-1504215680853-026ed2a45def?auto=format&fit=crop&w=900&q=85"
    },
    {
        "name": "BMW X7",
        "price": 10,
        "image": "https://images.unsplash.com/photo-1553440569-bcc63803a83d?auto=format&fit=crop&w=900&q=85"
    },
    {
        "name": "BMW X6",
        "price": 10,
        "image": "https://images.unsplash.com/photo-1542362567-b07e54358753?auto=format&fit=crop&w=900&q=85"
    },
    {
        "name": "MERCEDES CLS 63",
        "price": 20,
        "image": "https://images.unsplash.com/photo-1618843479313-40f8afb4b4d8?auto=format&fit=crop&w=900&q=85"
    },
    {
        "name": "MERCEDES MAYBACH",
        "price": 10,
        "image": "https://images.unsplash.com/photo-1563720223185-11003d516935?auto=format&fit=crop&w=900&q=85"
    },
    {
        "name": "MERCEDES YESHKA",
        "price": 10,
        "image": "https://images.unsplash.com/photo-1606664515524-ed2f786a0bd6?auto=format&fit=crop&w=900&q=85"
    },
    {
        "name": "MERCEDES AKULA",
        "price": 15,
        "image": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?auto=format&fit=crop&w=900&q=85"
    },
    {
        "name": "MERCEDES ZAYCHIK",
        "price": 10,
        "image": "https://images.unsplash.com/photo-1494976388531-d1058494cdd8?auto=format&fit=crop&w=900&q=85"
    },
    {
        "name": "FORD",
        "price": 15,
        "image": "https://images.unsplash.com/photo-1553440569-bcc63803a83d?auto=format&fit=crop&w=900&q=85"
    },
    {
        "name": "FORMULA 1",
        "price": 10,
        "image": "https://images.unsplash.com/photo-1533105079780-92b9be482077?auto=format&fit=crop&w=900&q=85"
    },
    {
        "name": "FORMULA 2",
        "price": 10,
        "image": "https://images.unsplash.com/photo-1544829099-b9a0c07fad1a?auto=format&fit=crop&w=900&q=85"
    },
    {
        "name": "FERRARI",
        "price": 10,
        "image": "https://images.unsplash.com/photo-1592198084033-aade902d1aae?auto=format&fit=crop&w=900&q=85"
    },
    {
        "name": "LOMBARDINI",
        "price": 10,
        "image": "https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?auto=format&fit=crop&w=900&q=85"
    },
    {
        "name": "BUGATTI",
        "price": 10,
        "image": "https://images.unsplash.com/photo-1544636331-e26879cd4d9b?auto=format&fit=crop&w=900&q=85"
    }
]


# =========================================================
# АКАУНТҲО
# =========================================================

accounts = [
    {
        "name": "FULL ACCOUNT",
        "price": 180,
        "cars": "212 мошин",
        "coins": "500K танга",
        "money": "50 млн сум",
        "extra": "Full аккаунт"
    },
    {
        "name": "ACCOUNT 150",
        "price": 150,
        "cars": "190 мошин",
        "coins": "500K танга",
        "money": "50 млн сум",
        "extra": "Дигар чизҳо"
    },
    {
        "name": "ACCOUNT 100",
"price": 100,
        "cars": "150 мошин",
        "coins": "500K танга",
        "money": "50 млн сум",
        "extra": "Дигар чизҳо"
    },
    {
        "name": "ACCOUNT 80",
        "price": 80,
        "cars": "100 мошин",
        "coins": "500K танга",
        "money": "50 млн сум",
        "extra": "Дигар чизҳо"
    },
    {
        "name": "KING ACCOUNT",
        "price": 50,
        "cars": "80 мошин",
        "coins": "500K танга",
        "money": "50 млн сум",
        "extra": "KING"
    }
]


# =========================================================
# WHATSAPP LINK
# =========================================================

def whatsapp_link(text):
    return f"https://wa.me/{WHATSAPP}?text={quote(text)}"


# =========================================================
# HTML
# =========================================================

HTML = r"""
<!DOCTYPE html>
<html lang="tg">

<head>

<meta charset="UTF-8">

<meta name="viewport"
      content="width=device-width, initial-scale=1.0">

<title>carparking.xxm</title>

<style>

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    font-family: Arial, Helvetica, sans-serif;
    background: #020b18;
    color: white;
}


/* =====================================================
   AGE SCREEN
===================================================== */

#ageScreen {

    position: fixed;

    top: 0;
    left: 0;

    width: 100%;
    height: 100%;

    z-index: 99999;

    display: flex;

    justify-content: center;
    align-items: center;

    padding: 20px;

    background:
        linear-gradient(
            rgba(0, 15, 35, .82),
            rgba(0, 5, 15, .96)
        ),
        url("https://images.unsplash.com/photo-1503376780353-7e6692767b70?auto=format&fit=crop&w=1600&q=90")
        center / cover;
}


.age-box {

    width: 100%;
    max-width: 430px;

    padding: 35px 25px;

    text-align: center;

    border-radius: 25px;

    background: rgba(3, 24, 48, .97);

    border: 1px solid #168cff;

    box-shadow:
        0 0 45px rgba(0, 140, 255, .35);
}


.age-logo {

    color: #22aaff;

    font-size: 32px;

    font-weight: 900;

    margin-bottom: 15px;
}


.age-car {

    font-size: 70px;

    margin-bottom: 10px;
}


.age-box h1 {

    margin-bottom: 10px;

    font-size: 28px;
}


.age-box p {

    color: #b7d5ee;

    margin-bottom: 20px;

    line-height: 1.5;
}


#ageInput {

    width: 100%;

    padding: 15px;

    border-radius: 12px;

    border: 1px solid #168cff;

    outline: none;

    background: #06182c;

    color: white;

    text-align: center;

    font-size: 18px;

    margin-bottom: 12px;
}


.enter-btn {

    width: 100%;

    padding: 15px;

    border: none;

    border-radius: 12px;

    cursor: pointer;

    color: white;

    font-size: 17px;

    font-weight: bold;

    background:
        linear-gradient(
            90deg,
            #0077ff,
            #00bfff
        );
}


#ageMessage {

    margin-top: 15px;

    font-weight: bold;

    line-height: 1.5;
}


/* =====================================================
   MAIN
===================================================== */

#mainSite {
    display: none;
}


/* =====================================================
   HEADER
===================================================== */

header {

    position: sticky;

    top: 0;

    z-index: 1000;

    background: rgba(2, 15, 31, .96);

    border-bottom: 1px solid #124b78;

    backdrop-filter: blur(10px);
}


.header-inner {

    max-width: 1200px;

    margin: auto;

    padding: 15px 20px;

    display: flex;

    justify-content: space-between;

    align-items: center;

    gap: 15px;
}


.logo {

    color: #20aaff;

    font-size: 25px;

    font-weight: 900;
}


.logo span {
    color: white;
}


.whatsapp {

    text-decoration: none;

    color: white;

    background: #0aa957;

    padding: 10px 15px;

    border-radius: 10px;

    font-weight: bold;
}
[16.08.2026 12:53] Muhamad: /* =====================================================
   HERO
===================================================== */

.hero {

    max-width: 1200px;

    min-height: 380px;

    margin: 25px auto;

    padding: 30px 20px;

    display: flex;

    flex-direction: column;

    justify-content: center;

    align-items: center;

    text-align: center;

    border-radius: 25px;

    background:
        linear-gradient(
            rgba(0, 55, 110, .60),
            rgba(1, 10, 24, .94)
        ),
        url("https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?auto=format&fit=crop&w=1600&q=90")
        center / cover;

    border: 1px solid #14669e;
}


.hero h1 {

    font-size: clamp(40px, 8vw, 70px);

    color: #24aaff;

    margin-bottom: 12px;
}


.hero p {

    color: #d3eaff;

    font-size: 19px;
}


/* =====================================================
   CONTAINER
===================================================== */

.container {

    width: 92%;

    max-width: 1200px;

    margin: auto;
}


/* =====================================================
   MENU
===================================================== */

.title {

    text-align: center;

    font-size: 30px;

    color: #2caaff;

    margin: 40px 0 20px;
}


.menu-grid {

    display: grid;

    grid-template-columns:
        repeat(
            auto-fit,
            minmax(210px, 1fr)
        );

    gap: 18px;
}


.menu-card {

    padding: 28px 18px;

    text-align: center;

    border-radius: 20px;

    cursor: pointer;

    background:
        linear-gradient(
            145deg,
            #092b4d,
            #06172c
        );

    border: 1px solid #14527e;

    transition: .2s;
}


.menu-card:hover {

    transform: translateY(-5px);

    border-color: #27aaff;

    box-shadow:
        0 10px 30px rgba(0, 145, 255, .2);
}


.menu-icon {

    font-size: 45px;

    margin-bottom: 12px;
}


.menu-card h3 {

    color: #2baaff;

    margin-bottom: 8px;
}


.menu-card p {

    color: #aac8e3;
}


/* =====================================================
   SECTIONS
===================================================== */

.section {

    margin-top: 50px;

    scroll-margin-top: 100px;
}


.section-title {

    display: flex;

    justify-content: space-between;

    align-items: center;

    gap: 10px;

    margin-bottom: 20px;
}


.section-title h2 {

    color: #2baaff;

    font-size: 28px;
}


.back-btn {

    padding: 9px 14px;

    border-radius: 9px;

    border: 1px solid #1b69a1;

    background: #082542;

    color: white;

    cursor: pointer;
}


/* =====================================================
   PRICE LIST
===================================================== */

.price-list {

    display: flex;

    flex-direction: column;

    gap: 10px;
}


.price-row {

    display: grid;

    grid-template-columns:
        1fr auto auto;

    align-items: center;

    gap: 15px;

    padding: 15px;

    border-radius: 13px;

    background: #08233e;

    border: 1px solid #124d7b;
}


.car-name {

    font-weight: bold;

    font-size: 17px;
}


.car-price {

    color: #35adff;

    font-weight: bold;

    white-space: nowrap;
}


.order-btn {

    display: inline-block;

    text-decoration: none;

    color: white;

    background: #0aa957;

    padding: 9px 14px;

    border-radius: 9px;

    font-weight: bold;

    white-space: nowrap;
}


.order-btn:hover {

    background: #08c465;
}


/* =====================================================
   ACCOUNTS
===================================================== */

.account-grid {

    display: grid;

    grid-template-columns:
        repeat(
            auto-fit,
            minmax(230px, 1fr)
        );

    gap: 18px;
}


.account-card {

    padding: 23px;

    border-radius: 20px;

    background:
        linear-gradient(
            145deg,
            #0b3155,
            #061a31
        );

    border: 1px solid #176394;
}


.account-card.king {

    border-color: #f4c932;

    box-shadow:
        0 0 25px rgba(244, 201, 50, .12);
}
[16.08.2026 12:53] Muhamad: .account-card h3 {

    color: #2daaff;

    font-size: 22px;

    margin-bottom: 15px;
}


.account-card.king h3 {

    color: #ffd83d;
}


.account-card ul {

    list-style: none;

    color: #d0e7fa;

    line-height: 2;

    margin-bottom: 15px;
}


.account-price {

    font-size: 24px;

    font-weight: bold;

    color: #42b4ff;

    margin-bottom: 15px;
}


.account-card.king .account-price {

    color: #ffd83d;
}


.full-order {

    display: block;

    text-align: center;
}


/* =====================================================
   CAR PHOTOS
===================================================== */

.cars-grid {

    display: grid;

    grid-template-columns:
        repeat(
            auto-fit,
            minmax(230px, 1fr)
        );

    gap: 18px;
}


.car-card {

    overflow: hidden;

    border-radius: 18px;

    background: #08243f;

    border: 1px solid #14547f;
}


.car-card img {

    width: 100%;

    height: 190px;

    display: block;

    object-fit: cover;
}


.car-info {

    padding: 15px;
}


.car-info h3 {

    margin-bottom: 8px;
}


.car-info .photo-price {

    color: #36aeff;

    font-size: 20px;

    font-weight: bold;

    margin-bottom: 12px;
}


/* =====================================================
   CONTACT
===================================================== */

.contact {

    margin-top: 45px;

    padding: 30px 20px;

    text-align: center;

    border-radius: 20px;

    background:
        linear-gradient(
            145deg,
            #092e50,
            #06182c
        );

    border: 1px solid #14547f;
}


.contact h2 {

    color: #2baaff;

    margin-bottom: 12px;
}


.contact p {

    color: #c2ddf2;

    margin-bottom: 18px;
}


.contact-btn {

    display: inline-block;

    text-decoration: none;

    color: white;

    background: #0aa957;

    padding: 13px 22px;

    border-radius: 12px;

    font-weight: bold;
}


/* =====================================================
   FOOTER
===================================================== */

footer {

    margin-top: 50px;

    padding: 30px 20px;

    text-align: center;

    background: #020b18;

    border-top: 1px solid #123c60;

    color: #9dbbd4;

    line-height: 1.8;
}


footer strong {

    color: #27aaff;
}


/* =====================================================
   MOBILE
===================================================== */

@media (max-width: 650px) {

    .header-inner {

        flex-direction: column;
    }


    .price-row {

        grid-template-columns: 1fr;

        text-align: center;
    }


    .order-btn {

        width: 100%;

        text-align: center;
    }


    .hero {

        min-height: 300px;

        margin-top: 15px;
    }


    .section-title {

        flex-direction: column;

        align-items: stretch;
    }


    .back-btn {

        width: 100%;
    }

}

</style>

</head>


<body>


<!-- =====================================================
     AGE SCREEN
===================================================== -->

<div id="ageScreen">

    <div class="age-box">

        <div class="age-logo">
            carparking.xxm
        </div>

        <div class="age-car">
            🚗
        </div>

        <h1>
            Хуш омадед!
        </h1>

        <p>
            Барои ворид шудан ба carparking.xxm
            синну соли худро ворид кунед.
        </p>

        <input
            id="ageInput"
            type="number"
            min="1"
            max="100"
            placeholder="Синну соли шумо"
        >

        <button
            class="enter-btn"
            onclick="checkAge()"
        >
            ВОРИД ШУДАН
        </button>

        <div id="ageMessage"></div>

    </div>

</div>


<!-- =====================================================
     MAIN SITE
===================================================== -->

<div id="mainSite">


<header>

    <div class="header-inner">

        <div class="logo">
            🚗 carparking<span>.xxm</span>
        </div>
[16.08.2026 12:53] Muhamad: <a
            class="whatsapp"
            href="{{ whatsapp }}"
            target="_blank"
        >
            💬 WhatsApp
        </a>

    </div>

</header>


<main class="container">


<!-- =====================================================
     HERO
===================================================== -->

<section class="hero">

    <h1>
        carparking.xxm
    </h1>

    <p>
        🚗 Мошинҳо &nbsp; • &nbsp;
        👤 Аккаунтҳо &nbsp; • &nbsp;
        💰 Нархҳо
    </p>

</section>


<!-- =====================================================
     MENU
===================================================== -->

<h2 class="title">
    📋 МЕНЮ
</h2>


<div class="menu-grid">


    <div
        class="menu-card"
        onclick="showSection('prices')"
    >

        <div class="menu-icon">
            💰
        </div>

        <h3>
            НАРХНОМА
        </h3>

        <p>
            Нархҳои мошинҳо
        </p>

    </div>


    <div
        class="menu-card"
        onclick="showSection('accounts')"
    >

        <div class="menu-icon">
            👤
        </div>

        <h3>
            НАРХИ АКАУНТҲО
        </h3>

        <p>
            Аккаунтҳои фурӯшӣ
        </p>

    </div>


    <div
        class="menu-card"
        onclick="showSection('cars')"
    >

        <div class="menu-icon">
            🖼️
        </div>

        <h3>
            СУРАТҲОИ МОШИНҲО
        </h3>

        <p>
            Расмҳо ва нархҳо
        </p>

    </div>


</div>


<!-- =====================================================
     PRICE LIST
===================================================== -->

<section
    id="prices"
    class="section"
>

    <div class="section-title">

        <h2>
            💰 НАРХНОМА
        </h2>

        <button
            class="back-btn"
            onclick="backToMenu()"
        >
            ← Меню
        </button>

    </div>


    <div class="price-list">

        {% for car in cars %}

        <div class="price-row">

            <span class="car-name">
                {{ car.name }}
            </span>

            <span class="car-price">
                {{ car.price }} сомонӣ
            </span>

            <a
                class="order-btn"
                href="{{ car.order }}"
                target="_blank"
            >
                ЗАКАЗ
            </a>

        </div>

        {% endfor %}

    </div>

</section>


<!-- =====================================================
     ACCOUNTS
===================================================== -->

<section
    id="accounts"
    class="section"
>

    <div class="section-title">

        <h2>
            👤 НАРХИ АКАУНТҲО
        </h2>

        <button
            class="back-btn"
            onclick="backToMenu()"
        >
            ← Меню
        </button>

    </div>


    <div class="account-grid">

        {% for account in accounts %}

        <div
            class="account-card
            {% if account.name == 'KING ACCOUNT' %}
            king
            {% endif %}"
        >

            <h3>

                {% if account.name == "KING ACCOUNT" %}
                    👑
                {% endif %}

                {{ account.name }}

            </h3>


            <ul>

                <li>
                    🚗 {{ account.cars }}
                </li>

                <li>
                    🪙 {{ account.coins }}
                </li>

                <li>
                    💵 {{ account.money }}
                </li>

                <li>
                    ⭐ {{ account.extra }}
                </li>

            </ul>


            <div class="account-price">
                {{ account.price }} сомонӣ
            </div>


            <a
                class="order-btn full-order"
                href="{{ account.order }}"
                target="_blank"
            >
                ЗАКАЗ
            </a>

        </div>

        {% endfor %}

    </div>

</section>
[16.08.2026 12:53] Muhamad: <!-- =====================================================
     CAR PHOTOS
===================================================== -->

<section
    id="cars"
    class="section"
>

    <div class="section-title">

        <h2>
            🖼️ СУРАТҲОИ МОШИНҲО
        </h2>

        <button
            class="back-btn"
            onclick="backToMenu()"
        >
            ← Меню
        </button>

    </div>


    <div class="cars-grid">

        {% for car in cars %}

        <div class="car-card">

            <img
                src="{{ car.image }}"
                alt="{{ car.name }}"
            >

            <div class="car-info">

                <h3>
                    {{ car.name }}
                </h3>

                <div class="photo-price">
                    {{ car.price }} сомонӣ
                </div>

                <a
                    class="order-btn full-order"
                    href="{{ car.order }}"
                    target="_blank"
                >
                    ЗАКАЗ
                </a>

            </div>

        </div>

        {% endfor %}

    </div>

</section>


<!-- =====================================================
     CONTACT
===================================================== -->

<section class="contact">

    <h2>
        📱 БАРОИ ХАРИД
    </h2>

    <p>
        Барои харидани мошин ё аккаунт
        ба WhatsApp-и мо нависед.
    </p>

    <a
        class="contact-btn"
        href="{{ whatsapp }}"
        target="_blank"
    >
        💬 НАВИСЕД ДАР WHATSAPP
    </a>

</section>


</main>


<footer>

    <div>
        🚗 <strong>carparking.xxm</strong>
    </div>

    <div>
        📱 WhatsApp:
        <strong>+992 104143449</strong>
    </div>

    <div>
        © 2026 carparking.xxm
    </div>

</footer>


</div>


<!-- =====================================================
     JAVASCRIPT
===================================================== -->

<script>


function checkAge() {

    const input =
        document.getElementById("ageInput");

    const message =
        document.getElementById("ageMessage");

    const age =
        Number(input.value);


    if (!age) {

        message.style.color = "#ffd43b";

        message.innerText =
            "⚠️ Лутфан синну соли худро ворид кунед.";

        return;
    }


    if (age >= 13) {

        message.style.color = "#35e879";

        message.innerText =
            "✅ Шумо метавонед ба сайт дароед.";

        setTimeout(function() {

            document.getElementById(
                "ageScreen"
            ).style.display = "none";


            document.getElementById(
                "mainSite"
            ).style.display = "block";


            window.scrollTo(0, 0);

        }, 600);

    } else {

        message.style.color = "#ff5555";

        message.innerText =
            "❌ Шумо ҳоло кӯдак ҳастед ва ба ин сайт даромада наметавонед.";

    }

}


function showSection(id) {

    const sections =
        document.querySelectorAll(".section");


    sections.forEach(function(section) {

        section.style.display = "none";

    });


    const selected =
        document.getElementById(id);


    selected.style.display = "block";


    setTimeout(function() {

        selected.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

    }, 50);

}


function backToMenu() {

    const sections =
        document.querySelectorAll(".section");


    sections.forEach(function(section) {

        section.style.display = "none";

    });


    window.scrollTo({
        top: 0,
        behavior: "smooth"
    });

}


document
    .getElementById("ageInput")
    .addEventListener(
        "keydown",
        function(event) {

            if (event.key === "Enter") {

                checkAge();

            }

        }
    );


</script>


</body>

</html>
"""


# =========================================================
# САХИФАИ АСОСӢ
# =========================================================

@app.route("/")
def home():
 # Сохтани WhatsApp-и умумӣ
    main_whatsapp = whatsapp_link(
        "Салом, ман барои харид навиштам."
    )

    # Link барои ҳар мошин
    for car in cars:

        car["order"] = whatsapp_link(
            f"Салом, ман {car['name']} - "
            f"{car['price']} сомонӣ фармоиш додан мехоҳам."
        )

    # Link барои ҳар аккаунт
    for account in accounts:

        account["order"] = whatsapp_link(
            f"Салом, ман {account['name']} - "
            f"{account['price']} сомонӣ фармоиш додан мехоҳам."
        )

    return render_template_string(
        HTML,
        cars=cars,
        accounts=accounts,
        whatsapp=main_whatsapp
    )


# =========================================================
# ЗАПУСК
# =========================================================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )