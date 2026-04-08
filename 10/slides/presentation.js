// Presentation Controller
window.slides = window.slides || [];

class Presentation {
    constructor() {
        this.currentSlide = 0;
        this.totalSlides = window.slides.length;
        this.init();
    }

    init() {
        this.render();
        this.attachEventListeners();
        this.updateCounter();
    }

    render() {
        const slidesContainer = document.getElementById('slides');
        slidesContainer.innerHTML = '';
        
        if (this.totalSlides > 0) {
            const slideHtml = window.slides[this.currentSlide].render();
            slidesContainer.innerHTML = slideHtml;
        }
    }

    next() {
        if (this.currentSlide < this.totalSlides - 1) {
            this.currentSlide++;
            this.render();
            this.updateCounter();
        }
    }

    prev() {
        if (this.currentSlide > 0) {
            this.currentSlide--;
            this.render();
            this.updateCounter();
        }
    }

    goToSlide(slideNumber) {
        if (slideNumber >= 0 && slideNumber < this.totalSlides) {
            this.currentSlide = slideNumber;
            this.render();
            this.updateCounter();
        }
    }

    updateCounter() {
        const slideNumber = document.getElementById('slideNumber');
        const totalSlides = document.getElementById('totalSlides');
        if (slideNumber) slideNumber.textContent = this.currentSlide + 1;
        if (totalSlides) totalSlides.textContent = this.totalSlides;
    }

    attachEventListeners() {
        const prevBtn = document.getElementById('prevBtn');
        const nextBtn = document.getElementById('nextBtn');

        if (prevBtn) {
            prevBtn.addEventListener('click', () => this.prev());
        }
        if (nextBtn) {
            nextBtn.addEventListener('click', () => this.next());
        }

        // Keyboard navigation
        document.addEventListener('keydown', (e) => {
            if (e.key === 'ArrowRight' || e.key === ' ') {
                e.preventDefault();
                this.next();
            } else if (e.key === 'ArrowLeft') {
                e.preventDefault();
                this.prev();
            }
        });
    }
}

// Initialize presentation when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    window.presentation = new Presentation();
});
