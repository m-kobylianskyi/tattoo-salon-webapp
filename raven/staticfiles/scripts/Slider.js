class Slider {
    selectors = {
        slider: '[data-js-slider]',
        sliderPrev: '[data-js-slider-prev]',
        sliderNext: '[data-js-slider-next]',
    }
    constructor(){
        this.slider = document.querySelector(this.selectors.slider)
        this.sliderPrev = document.querySelector(this.selectors.sliderPrev)
        this.sliderNext = document.querySelector(this.selectors.sliderNext)
        this.bindEvents();
    }
     getScrollAmount = () => {
        const firstSlide = this.slider.querySelector('img, .slide, [class*="slide"]');
        if (firstSlide) {
            const style = window.getComputedStyle(this.slider);
            const gap = parseInt(style.gap) || 0;
            return firstSlide.offsetWidth + gap;
        }
        return this.slider.clientWidth;
    }
    onPrevClick = () => {
        this.slider.scrollBy({
            left: -this.getScrollAmount(),
            behavior: 'smooth'
        })
    }
    onNextClick = () => {
        this.slider.scrollBy({
            left: this.getScrollAmount(),
            behavior: 'smooth'
        })
        
    }
    bindEvents(){
        this.sliderPrev.addEventListener('click', this.onPrevClick)
        this.sliderNext.addEventListener('click', this.onNextClick)
    }
}

export default Slider;