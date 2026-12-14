# Day 3 - Backend Server, Async & API Design
# Backend Fundamentals (Simple Definitions)

## Sync vs. Async
* **Sync (Synchronous):** Doing one job at a time in strict order. You wait for the first task to completely finish before starting the next one—like a cashier who waits for your coffee to be brewed before taking the next customer's order.
* **Async (Asynchronous):** Starting a slow job and working on other things while waiting for it to finish—like taking an order, handing out a buzzer, and serving other customers until the drink is ready.

## Event Loop
A traffic manager inside your program that constantly checks a list of waiting jobs. The moment one job pauses to wait for something slow (like reading from a database), the manager switches to another ready job so your program never wastes time sitting idle.

## Routing and Middleware
* **Routing:** The receptionist that looks at the web address a user requested (such as `/tasks` or `/login`) and directs it to the exact code meant to handle it.
* **Middleware:** A checkpoint placed in front of your main code. Every request passes through it first—for jobs like checking if the person is logged in or recording visit logs—before moving forward.

## Input Validation
Checking data sent by a user before your program trusts or saves it. For example, making sure a required name is not blank, an age is actually a number, or a field is not too long—so bad data cannot break your app.

## API Design Best Practices
Simple habits that make your backend easy and predictable for others to use:
* Use clear, simple web addresses named after things (like `/tasks`), not random words.
* Match each action to its purpose (reading data should never accidentally delete it).
* Always send back clear, consistent answers—especially when something goes wrong, so the user knows why.

## Authentication Basics (JWT)
* **Authentication:** Proving who you are, usually by entering an email and password.
* **JWT (JSON Web Token):** A digital wristband the server gives you after you log in. It holds your basic identity and carries a tamper-proof stamp from the server. On every visit after that, you just show the wristband instead of typing your password again.