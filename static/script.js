/* ==========================================
   AI FAQ Chatbot - JavaScript
   Frontend Logic & Interactions
   ========================================== */

// ==========================================
// Configuration
// ==========================================

const API_BASE = "http://localhost:5000/api";
let chatMessages = [];
let categories = [];

// ==========================================
// DOM Elements
// ==========================================

const chatForm = document.getElementById("chat-form");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");
const chatMessagesContainer = document.getElementById("chat-messages");
const welcomeMessage = document.getElementById("welcome-message");
const clearChatBtn = document.getElementById("clear-chat-btn");
const resetBtn = document.getElementById("reset-btn");
const categoryFilter = document.getElementById("category-filter");
const faqList = document.getElementById("faq-list");
const searchInput = document.getElementById("search-input");
const totalFaqsEl = document.getElementById("total-faqs");
const chatCountEl = document.getElementById("chat-count");
const categoriesCountEl = document.getElementById("categories-count");

// ==========================================
// Initialization
// ==========================================

document.addEventListener("DOMContentLoaded", () => {
  console.log("🤖 AI FAQ Chatbot loaded");
  loadCategories();
  loadFAQs();
  updateStats();
});

// ==========================================
// Chat Functions
// ==========================================

/**
 * Send user message and get bot response
 */
chatForm.addEventListener("submit", async (e) => {
  e.preventDefault();

  const question = userInput.value.trim();
  if (!question) return;

  // Add user message to UI
  addMessage("user", question);
  userInput.value = "";

  // Remove welcome message if this is first message
  if (chatMessages.length === 1) {
    welcomeMessage.style.display = "none";
  }

  // Send to server and get response
  try {
    sendBtn.disabled = true;
    const response = await askChatbot(question);

    if (response.status === "success") {
      addMessage("bot", response.answer, {
        confidence: response.confidence,
        category: response.category,
        isRelevant: response.is_relevant,
      });
    } else {
      addMessage("bot", response.answer || "Error getting response", {
        confidence: 0,
        isRelevant: false,
      });
    }

    updateStats();
  } catch (error) {
    console.error("Error:", error);
    addMessage("bot", "❌ Error: Could not connect to server");
  } finally {
    sendBtn.disabled = false;
    userInput.focus();
  }
});

/**
 * Add message to chat display
 */
function addMessage(type, content, metadata = {}) {
  chatMessages.push({ type, content, metadata });

  const messageDiv = document.createElement("div");
  messageDiv.className = `message ${type}`;

  const avatar = document.createElement("div");
  avatar.className = "message-avatar";
  avatar.textContent = type === "user" ? "👤" : "🤖";

  const bubble = document.createElement("div");
  bubble.className = "message-bubble";

  const contentDiv = document.createElement("div");
  contentDiv.className = "message-content";
  contentDiv.textContent = content;
  bubble.appendChild(contentDiv);

  // Add metadata for bot messages
  if (type === "bot" && metadata.confidence !== undefined) {
    const meta = document.createElement("div");
    meta.className = "message-meta";

    if (metadata.confidence > 0) {
      const confidenceBadge = document.createElement("span");
      confidenceBadge.className = "confidence-badge";
      confidenceBadge.textContent = `✅ ${metadata.confidence}%`;
      meta.appendChild(confidenceBadge);
    }

    if (metadata.category) {
      const categoryBadge = document.createElement("span");
      categoryBadge.className = "category-badge";
      categoryBadge.textContent = `📁 ${metadata.category}`;
      meta.appendChild(categoryBadge);
    }

    bubble.appendChild(meta);
  }

  messageDiv.appendChild(avatar);
  messageDiv.appendChild(bubble);
  chatMessagesContainer.appendChild(messageDiv);

  // Scroll to bottom
  chatMessagesContainer.scrollTop = chatMessagesContainer.scrollHeight;
}

/**
 * Send question to chatbot API
 */
async function askChatbot(question) {
  try {
    const response = await fetch(`${API_BASE}/ask`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ question }),
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    console.error("Error:", error);
    throw error;
  }
}

// ==========================================
// Clear and Reset Functions
// ==========================================

clearChatBtn.addEventListener("click", async () => {
  if (confirm("Are you sure you want to clear the chat?")) {
    try {
      await fetch(`${API_BASE}/clear`, { method: "POST" });
      chatMessages = [];
      chatMessagesContainer.innerHTML = "";
      welcomeMessage.style.display = "block";
      updateStats();
    } catch (error) {
      console.error("Error clearing chat:", error);
    }
  }
});

resetBtn.addEventListener("click", () => {
  location.reload();
});

// ==========================================
// FAQ Functions
// ==========================================

/**
 * Load and display all FAQs
 */
async function loadFAQs(category = "All") {
  try {
    const url =
      category === "All"
        ? `${API_BASE}/faqs`
        : `${API_BASE}/faqs?category=${category}`;

    const response = await fetch(url);
    const data = await response.json();

    displayFAQs(data.faqs);
  } catch (error) {
    console.error("Error loading FAQs:", error);
    faqList.innerHTML = "<p>Error loading FAQs</p>";
  }
}

/**
 * Display FAQs in the list
 */
function displayFAQs(faqs) {
  faqList.innerHTML = "";

  if (faqs.length === 0) {
    faqList.innerHTML =
      '<p style="text-align: center; color: rgba(226, 232, 240, 0.6);">No FAQs found</p>';
    return;
  }

  faqs.forEach((faq, index) => {
    const faqItem = document.createElement("div");
    faqItem.className = "faq-item";
    faqItem.innerHTML = `
            <div class="faq-header" onclick="toggleFAQ(this)">
                <div class="faq-question">❓ ${faq.question}</div>
                <div class="faq-toggle">▼</div>
            </div>
            <div class="faq-content">
                <div class="faq-answer">
                    ${faq.answer}
                    <div class="faq-category">📁 Category: ${faq.category || "General"}</div>
                </div>
            </div>
        `;
    faqList.appendChild(faqItem);
  });
}

/**
 * Toggle FAQ expansion
 */
function toggleFAQ(header) {
  const item = header.parentElement;
  item.classList.toggle("active");
}

/**
 * Load categories for filter
 */
async function loadCategories() {
  try {
    const response = await fetch(`${API_BASE}/categories`);
    const data = await response.json();
    categories = data.categories;

    // Populate category select
    categories.forEach((category) => {
      const option = document.createElement("option");
      option.value = category;
      option.textContent = category;
      categoryFilter.appendChild(option);
    });
  } catch (error) {
    console.error("Error loading categories:", error);
  }
}

/**
 * Handle category filter change
 */
categoryFilter.addEventListener("change", (e) => {
  loadFAQs(e.target.value);
});

/**
 * Handle FAQ search
 */
let searchTimeout;
searchInput.addEventListener("input", (e) => {
  clearTimeout(searchTimeout);

  const keyword = e.target.value.trim();

  if (!keyword) {
    loadFAQs(categoryFilter.value);
    return;
  }

  searchTimeout = setTimeout(async () => {
    try {
      const response = await fetch(`${API_BASE}/search`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ keyword }),
      });

      const data = await response.json();
      displayFAQs(data.results);
    } catch (error) {
      console.error("Error searching FAQs:", error);
    }
  }, 300); // Debounce search
});

// ==========================================
// Stats Functions
// ==========================================

/**
 * Update statistics display
 */
async function updateStats() {
  try {
    const response = await fetch(`${API_BASE}/stats`);
    const data = await response.json();

    totalFaqsEl.textContent = data.total_faqs;
    chatCountEl.textContent = data.chat_count;
    categoriesCountEl.textContent = data.categories;
  } catch (error) {
    console.error("Error updating stats:", error);
  }
}

// ==========================================
// Utility Functions
// ==========================================

/**
 * Format timestamp
 */
function formatTime(date) {
  return date.toLocaleTimeString("en-US", {
    hour: "2-digit",
    minute: "2-digit",
  });
}

/**
 * Highlight text in search results
 */
function highlightText(text, keyword) {
  if (!keyword) return text;

  const regex = new RegExp(`(${keyword})`, "gi");
  return text.replace(regex, "<mark>$1</mark>");
}

// ==========================================
// Keyboard Shortcuts
// ==========================================

document.addEventListener("keydown", (e) => {
  // Focus input with Ctrl+/
  if (e.ctrlKey && e.key === "/") {
    e.preventDefault();
    userInput.focus();
  }

  // Clear chat with Ctrl+L
  if (e.ctrlKey && e.key === "l") {
    e.preventDefault();
    clearChatBtn.click();
  }
});

// ==========================================
// Error Handling
// ==========================================

window.addEventListener("error", (event) => {
  console.error("Global error:", event.error);
});

// ==========================================
// Console Info
// ==========================================

console.log(
  "%c🤖 AI FAQ Chatbot",
  "color: #00d4ff; font-size: 20px; font-weight: bold;",
);
console.log("%cPowered by NLP & Flask", "color: #4caf50; font-size: 12px;");
console.log("%cAPI Base:", "color: #ffb300; font-weight: bold;", API_BASE);
console.log("%cKeyboard Shortcuts:", "color: #ffb300; font-weight: bold;");
console.log("  Ctrl+/ - Focus input");
console.log("  Ctrl+L - Clear chat");
