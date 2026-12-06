const socket = io();

const form = document.getElementById("comment-form");
const usernameInput = document.getElementById("username");
const messageInput = document.getElementById("message");
const commentsDiv = document.getElementById("comments");
const statusText = document.getElementById("status");

// Display connection status
socket.on("connect", function () {
    statusText.textContent = "Connected! You can post comments.";
});

socket.on("disconnect", function () {
    statusText.textContent = "Disconnected. Reconnecting...";
});

socket.on("connect_error", function () {
    statusText.textContent = "Connection error. Please try again.";
});

// Submit new comment
form.addEventListener("submit", function (event) {
    event.preventDefault();

    const username = usernameInput.value.trim();
    const message = messageInput.value.trim();

    if (!username || !message) {
        alert("Please enter your name and comment.");
        return;
    }

    if (!socket.connected) {
        alert("Server is disconnected. Please try again.");
        return;
    }

    socket.emit("add_comment", {
        username: username,
        message: message
    });

    messageInput.value = "";
});

// Receive new comments from server
socket.on("new_comment", function (data) {
    const comment = document.createElement("div");
    comment.className = "comment";

    const heading = document.createElement("h3");
    heading.textContent = data.username;

    const paragraph = document.createElement("p");
    paragraph.textContent = data.message;

    comment.appendChild(heading);
    comment.appendChild(paragraph);

    commentsDiv.prepend(comment);
});

// Handle server errors
socket.on("comment_error", function (data) {
    alert(data.message);
});