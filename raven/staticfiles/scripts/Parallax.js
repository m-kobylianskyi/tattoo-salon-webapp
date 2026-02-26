class Parallax {
    selectors = {
        body: '[data-js-body]',
    }
    
    constructor(){
        this.body = document.querySelector(this.selectors.body)
        if (window.innerWidth <= 768) {
            return;
        }        
        const scrollPosition = window.scrollY / 2;
        this.body.style.backgroundPosition = `center -${scrollPosition}px`;
        window.addEventListener("scroll", () => {
            const scrollPosition = window.scrollY / 2;
            this.body.style.backgroundPosition = `center -${scrollPosition}px`;
        });
    }
}

export default Parallax;