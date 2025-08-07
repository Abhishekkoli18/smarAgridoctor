// static/js/script.js

AOS.init({
  duration: 1000,  // Animation duration in milliseconds
  offset: 120,     // Offset from the trigger point
  once: true       // Animate only once
});
document.addEventListener("DOMContentLoaded", function() {
  // Smooth scroll for anchor links
  const links = document.querySelectorAll('a[href^="#"]');
  for (const link of links) {
    link.addEventListener("click", function(e) {
      e.preventDefault();
      const targetId = this.getAttribute("href").substring(1);
      const targetElement = document.getElementById(targetId);
      if (targetElement) {
        targetElement.scrollIntoView({ behavior: "smooth" });
      }
    });
  }
});
// Function to toggle the mobile menu
function toggleMenu() {
    const menu = document.getElementById("mobile-menu");
    if (menu.style.display === "block") {
        menu.style.display = "none";
    } else {
        menu.style.display = "block";
    }
    }   
// Function to close the mobile menu
function closeMenu() {
    const menu = document.getElementById("mobile-menu");
    menu.style.display = "none";
}
// Function to handle the search functionality
function searchFunction() {
    const input = document.getElementById("search-input");
    const filter = input.value.toLowerCase();
    const items = document.querySelectorAll(".search-item");
    
    items.forEach(item => {
        const text = item.textContent || item.innerText;
        if (text.toLowerCase().indexOf(filter) > -1) {
            item.style.display = "";
        } else {
            item.style.display = "none";
        }
    });
}
// Function to handle the search input
function handleSearchInput(event) {
    const input = event.target;
    const searchButton = document.getElementById("search-button");
    
    if (input.value.trim() !== "") {
        searchButton.disabled = false;
    } else {
        searchButton.disabled = true;
    }
}
// Function to handle the search button click
function handleSearchButtonClick() {
    const input = document.getElementById("search-input");
    if (input.value.trim() !== "") {
        // Perform search action here
        console.log("Searching for:", input.value);
    }
}
// Function to handle the login form submission
function handleLogin(event) {
    event.preventDefault(); // Prevent the default form submission
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    // Perform login validation here
    if (username && password) {
        console.log("Logging in with:", username);
        // Redirect to the dashboard or perform further actions
        window.location.href = "dashboard.html"; // Example redirect
    } else {
        alert("Please enter both username and password.");
    }
}
// Function to handle the registration form submission
function handleRegister(event) {    
    event.preventDefault(); // Prevent the default form submission
    const username = document.getElementById("reg-username").value;
    const email = document.getElementById("reg-email").value;
    const password = document.getElementById("reg-password").value;

    // Perform registration validation here
    if (username && email && password) {
        console.log("Registering with:", username, email);
        // Redirect to the login page or perform further actions
        window.location.href = "login.html"; // Example redirect
    } else {
        alert("Please fill in all fields.");
    }
}
// Function to handle the contact form submission
function handleContact(event) {
    event.preventDefault(); // Prevent the default form submission
    const name = document.getElementById("contact-name").value;
    const email = document.getElementById("contact-email").value;
    const message = document.getElementById("contact-message").value;

    // Perform contact form validation here
    if (name && email && message) {
        console.log("Contacting with:", name, email);
        // Show a success message or perform further actions
        alert("Thank you for contacting us, " + name + "!");
    } else {
        alert("Please fill in all fields.");
    }
}
// Function to handle the FAQ accordion
function toggleFAQ(event) {
    const faqItem = event.currentTarget;
    const answer = faqItem.querySelector(".faq-answer");
    
    // Toggle the display of the answer
    if (answer.style.display === "block") {
        answer.style.display = "none";
    } else {
        answer.style.display = "block";
    }
}
// Function to handle the feedback form submission
function handleFeedback(event) {
    event.preventDefault(); // Prevent the default form submission
    const name = document.getElementById("feedback-name").value;
    const email = document.getElementById("feedback-email").value;
    const feedback = document.getElementById("feedback-message").value;

    // Perform feedback validation here
    if (name && email && feedback) {
        console.log("Feedback from:", name, email);
        // Show a success message or perform further actions
        alert("Thank you for your feedback, " + name + "!");
    } else {
        alert("Please fill in all fields.");
    }
}  
// Function to handle the crop disease detection form submission
function handleCropDiseaseDetection(event) {
    event.preventDefault(); // Prevent the default form submission
    const cropName = document.getElementById("crop-name").value;
    const symptoms = document.getElementById("symptoms").value;

    // Perform crop disease detection validation here
    if (cropName && symptoms) {
        console.log("Detecting disease for:", cropName, symptoms);
        // Show a success message or perform further actions
        alert("Disease detection initiated for " + cropName + " with symptoms: " + symptoms);
    } else {
        alert("Please fill in all fields.");
    }
}