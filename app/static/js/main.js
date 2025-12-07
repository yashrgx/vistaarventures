// app/static/js/main.js

document.addEventListener("DOMContentLoaded", () => {
    console.log("Vistaar Ventures site JS loaded");
  
    const AUTO_SLIDE_INTERVAL_MS = 5000; // 5 seconds
  
    function setupCarousel(root) {
      if (!root) return;
  
      const track = root.querySelector("[data-carousel-track]");
      if (!track) return;
  
      const slides = Array.from(track.querySelectorAll(".carousel-slide"));
      if (!slides.length) return;
  
      const prevBtn = root.querySelector("[data-carousel-prev]");
      const nextBtn = root.querySelector("[data-carousel-next]");
      const dotsContainer = root.querySelector("[data-carousel-dots]");
  
      let currentIndex = 0;
      let autoTimer = null;
      const dots = [];
  
      // Create dots dynamically based on slide count
      if (dotsContainer) {
        dotsContainer.innerHTML = "";
        slides.forEach((_, index) => {
          const dot = document.createElement("button");
          dot.type = "button";
          dot.className = "carousel-dot" + (index === 0 ? " is-active" : "");
          dotsContainer.appendChild(dot);
          dots.push(dot);
  
          dot.addEventListener("click", () => {
            goToSlide(index);
            restartAutoSlide();
          });
        });
      }
  
      function applyTransform() {
        // Move the whole track horizontally: -100% per slide
        const offsetPercent = -currentIndex * 100;
        track.style.transform = `translateX(${offsetPercent}%)`;
  
        // Update active class on slides (optional, for debugging or future styling)
        slides.forEach((slide, index) => {
          if (index === currentIndex) {
            slide.classList.add("is-active");
          } else {
            slide.classList.remove("is-active");
          }
        });
  
        // Update dots
        dots.forEach((dot, index) => {
          if (index === currentIndex) {
            dot.classList.add("is-active");
          } else {
            dot.classList.remove("is-active");
          }
        });
      }
  
      function goToSlide(index) {
        if (!slides.length) return;
        const total = slides.length;
        currentIndex = ((index % total) + total) % total; // safe modulo
        applyTransform();
      }
  
      function nextSlide() {
        goToSlide(currentIndex + 1);
      }
  
      function prevSlide() {
        goToSlide(currentIndex - 1);
      }
  
      function startAutoSlide() {
        if (autoTimer) return;
        autoTimer = window.setInterval(nextSlide, AUTO_SLIDE_INTERVAL_MS);
      }
  
      function stopAutoSlide() {
        if (!autoTimer) return;
        window.clearInterval(autoTimer);
        autoTimer = null;
      }
  
      function restartAutoSlide() {
        stopAutoSlide();
        startAutoSlide();
      }
  
      // Wire arrows
      if (nextBtn) {
        nextBtn.addEventListener("click", () => {
          nextSlide();
          restartAutoSlide();
        });
      }
  
      if (prevBtn) {
        prevBtn.addEventListener("click", () => {
          prevSlide();
          restartAutoSlide();
        });
      }
  
      // Pause on hover for better UX
      root.addEventListener("mouseenter", stopAutoSlide);
      root.addEventListener("mouseleave", startAutoSlide);
  
      // Initial state
      applyTransform();
      startAutoSlide();
    }
  
    // Initialize all carousels on the page (currently just one)
    document.querySelectorAll("[data-carousel]").forEach(setupCarousel);
  });