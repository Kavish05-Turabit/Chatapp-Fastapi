const form = document.getElementById("message-form");
const messageElement = document.getElementById("response-area")

async function fetch_messages(params) {
    const chatbox = document.getElementById("chatbox");

    try {

        const response = await fetch('http://192.168.1.152:8080/messages');
        const messages = await response.json();

        chatbox.innerHTML = '';

        messages.forEach(msg => {
            const li = document.createElement("li");
            const time = msg.time.split('T')[1].slice(0,5);
            li.textContent = `User: ${msg.userid} at ${time} --- ${msg.content}`
            chatbox.appendChild(li)
        });

    } catch (error) {
        console.error("Error loading messages:", error);
    }
}

async function user_login(params) {
    const username = localStorage.getItem("username")

    if (!username) {
        const form = document.createElement('form');
        form.id = 'userform'

        const nameLabel = document.createElement('label');
        nameLabel.setAttribute('for', 'username');
        nameLabel.textContent = 'Username:';
        form.appendChild(nameLabel);
        
        const nameInput = document.createElement('input');
        nameInput.type = 'text';
        nameInput.id = 'username';
        nameInput.name = 'username';
        nameInput.required = true;
        form.appendChild(nameInput);

        form.appendChild(document.createElement('br'));

        const passLabel = document.createElement('label');
        passLabel.setAttribute('for', 'password');
        passLabel.textContent = 'Password:';
        form.appendChild(passLabel);
        
        const passInput = document.createElement('input');
        passInput.type = 'password';
        passInput.id = 'password';
        passInput.name = 'password';
        passInput.required = true;
        form.appendChild(passInput);

        form.appendChild(document.createElement('br'));

        const submitButton = document.createElement('button');
        submitButton.type = 'submit';
        submitButton.textContent = 'Submit';
        form.appendChild(submitButton);

        const loginform = document.getElementById('loginform');
        loginform.appendChild(form);

        loginform.addEventListener('submit',handle_login);
    } else {
        const statusbox = document.getElementById('status-area');
        statusbox.textContent = `Welcome ${username}`;
    }
}

async function handle_login(event) {
    event.preventDefault();
    const name = document.getElementById('username');
    const pass = document.getElementById('password');
    const statusbox = document.getElementById('status-area');

    try {
        const response = await fetch('http://192.168.1.152:8080/login' , {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({'username':name.value,'password':pass.value})
        });

        if (response.ok) {
            localStorage.setItem('username', name.value)
            const result = await response.json();

            const element = document.getElementById("element-id-to-delete");
            element.remove();
            statusbox.textContent = `Success! Welcome ${name.value}`;
            statusbox.style.color = 'green';
            console.log(result);
            fetch_messages();
        } else {
            statusbox.textContent = 'Error Logging In';
            statusbox.style.color = 'red';
        }
    } catch (error) {
        console.error('Error:', error);
        statusbox.textContent = error;
    }
}

document.addEventListener("DOMContentLoaded",() => {
    user_login();

    fetch_messages();

    setInterval(fetch_messages,5000);
});

form.addEventListener('submit', async function(event) {
    
    event.preventDefault();

    const formdata = new FormData(form);

    const data = Object.fromEntries(formdata.entries());
    const currentUser = localStorage.getItem("username");
    data.userid = currentUser

    try {
        const response = await fetch('http://192.168.1.152:8080/' , {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        if (response.ok) {
            const result = await response.json();
            messageElement.textContent = `Success! Message Sent!!`;
            messageElement.style.color = 'green';
            console.log(result);
            fetch_messages();
        } else {
            messageElement.textContent = 'Error sending Message.';
            messageElement.style.color = 'red';
        }
    } catch (error) {
        console.error('Error:', error);
        messageElement.textContent = error;
    }
});