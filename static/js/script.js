/*
    Author: Nandan Kumar
    Final Project: Global Script File
    File: static/js/script.js

    Description:
    Shared client-side helper utilities used across all pages.
    Handles authentication token storage, logout workflow,
    navigation shortcuts, secure API calls, and message helpers.
    Includes optional helpers for loading analytical reports
    used in the dashboard summary.
*/

/* ----------------------------------------------------------
   AUTH HELPERS
---------------------------------------------------------- */

// Remove the stored JWT token and username
function clearAuth() {
    localStorage.removeItem("access_token");
    localStorage.removeItem("username");
}

// Check if user is logged in
function isLoggedIn() {
    return localStorage.getItem("access_token") !== null;
}

// Redirect to login if not authenticated
function requireAuth() {
    if (!isLoggedIn()) {
        window.location.href = "/login";
    }
}

// Retrieve the JWT token
function getToken() {
    return localStorage.getItem("access_token");
}

/* ----------------------------------------------------------
   NAVIGATION
---------------------------------------------------------- */

// Safe redirect wrapper
function redirect(path) {
    window.location.href = path;
}

/* ----------------------------------------------------------
   MESSAGE HELPERS
---------------------------------------------------------- */

// Display UI messages
function setMessage(id, text, color = "#ffcccc") {
    const el = document.getElementById(id);
    if (el) {
        el.textContent = text;
        el.style.color = color;
    }
}

// Smooth fade-out effect for UI messages
function fadeOut(id, delay = 1500) {
    setTimeout(() => {
        const el = document.getElementById(id);
        if (el) {
            el.style.transition = "opacity 1s ease";
            el.style.opacity = "0";
        }
    }, delay);
}

/* ----------------------------------------------------------
   LOGOUT HANDLER
---------------------------------------------------------- */

// Clear session and navigate to logout page
function logoutUser() {
    clearAuth();
    redirect("/logout");
}

/* ----------------------------------------------------------
   SAFE API WRAPPER
---------------------------------------------------------- */

// Wrapper for authenticated API requests
async function safeFetch(url, options = {}) {
    const token = getToken();

    const headers = {
        "Content-Type": "application/json",
        ...(options.headers || {})
    };

    if (token) {
        headers["Authorization"] = "Bearer " + token;
    }

    return fetch(url, {
        ...options,
        headers
    });
}

/* ----------------------------------------------------------
   REPORT SUMMARY HELPERS (Final Project)
---------------------------------------------------------- */

// Fetch analytic summary from API
async function fetchReportSummary() {
    try {
        const res = await safeFetch("/reports/summary");

        if (!res.ok) {
            console.warn("Failed to load report summary.");
            return null;
        }

        return await res.json();
    } catch (err) {
        console.error("Error fetching report summary:", err);
        return null;
    }
}

// Render analytics in dashboard summary box
async function renderReportSummary(elementId) {
    const box = document.getElementById(elementId);
    if (!box) return;

    const summary = await fetchReportSummary();

    if (!summary) {
        box.innerHTML = "<p style='color:red;'>Failed to load report summary.</p>";
        return;
    }

    // Format operation count section
    const typeSummary = Object.entries(summary.by_type)
        .map(([key, value]) => key + ": " + "<strong>" + value + "</strong>")
        .join(" | ");

    box.innerHTML = `
        <p><strong>Total Calculations:</strong> ${summary.total}</p>
        <p><strong>Count by Operation Type:</strong> ${typeSummary}</p>
        <p><strong>Average Operand A:</strong> ${summary.avg_a.toFixed(2)}</p>
        <p><strong>Average Operand B:</strong> ${summary.avg_b.toFixed(2)}</p>
    `;
}
