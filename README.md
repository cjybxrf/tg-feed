<h1>tg feed</h1>

<h2>Описание</h2>
<p>
    Персональная фид лента для телеграм.
</p>

<h2>Стек</h2>
<ul>
    <li>Язык: Python 3.13.12</li>
    <li>Telegram user-bot: Telethon</li>
    <li>Для API_ID и API_HASH: dotenv</li>
    <li>Деплой: Docker</li>
</ul>

<h2>Установка</h2>
<p>
    <strong>Примечание:</strong> получить свои <code>API_ID</code> и <code>API_HASH</code> вы можете по ссылке <a href='https://my.telegram.org/'>https://my.telegram.org/</a>
</p>
<ol>
    <li>Скачайте этот репозиторий удобным вам способом. Например, если у вас установлен git, можете вставить в консоль: <code>git clone https://github.com/cjybxrf/tg-feed.git</code></li>
    <li>Переименуйте файл <code>.env.example</code> в <code>.env</code></li>
    <li>Подставьте туда свои:
        <ul>
            <li><code>API_ID</code></li>
            <li><code>API_HASH</code></li>
            <li>Каналы, откуда получать контент</li>
            <li>Канал, куда контент пересылать (либо себе в личку <code>TARGET_CHANNEL='me'</code>)</li>
        </ul>
    <li>Запустите Docker</li>
    <li>В консоли перейдите в папку с проектом и введите команду <code>make</code></li>
    <li>Telegram через консоль попросит ввести номер телефона, который вы указали при получении <code>API_ID</code> и <code>API_HASH</code></li>
    <li>Далее он пришлет код, который нужно будет ввести в консоль - так вы авторизуетесь</li>
    <li>В консоли нажмите <code>Ctrl + C</code> чтобы остановить выполнение программы</li>
    <li>Послее введите команду <code>make up</code> для удаление одноразового контейнера, который был нужен для авторизации, и команда соберет обычный</li>
    <li>Можно пользоваться</li>
</ol>
<p>Так же присутствуют команды:</p>
<ul>
    <li><code>make stop</code> - останавливает контейнер</li>
    <li><code>make start</code> - запускает контейнер</li>
    <li><code>make down</code> - аналог <code>docker compose down</code></li>
    <li><code>make clean</code> - аналог <code>docker compose down</code> с флагом <code>--volumes</code> и удалением папки сессии авторизации</li>
</ul>
