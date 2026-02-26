class GalerieNav {
    selectors = {
        galerieAlles: '[data-js-galerie-alles]',
        galerieTattoos: '[data-js-galerie-tattoos]',
        galeriePiercings: '[data-js-galerie-piercings]',
        galerieHaar: '[data-js-galerie-haar]',
        galerieItems: '[data-js-galerie-item]', // Gallery items to filter
    }

    stateClasses = {
        isActive: 'is-active',
        isHidden: 'visually-hidden',
    }

    constructor() {
        this.galerieAlles = document.querySelector(this.selectors.galerieAlles)
        this.galerieTattoos = document.querySelector(this.selectors.galerieTattoos)
        this.galeriePiercings = document.querySelector(this.selectors.galeriePiercings)
        this.galerieHaar = document.querySelector(this.selectors.galerieHaar)
        this.galerieItems = document.querySelectorAll(this.selectors.galerieItems)
        
        this.navButtons = [
            this.galerieAlles,
            this.galerieTattoos,
            this.galeriePiercings,
            this.galerieHaar
        ]
        
        this.bindEvents()
        this.showAll() // Show all items on init
    }

    onAlles = () => {
        this.setActiveButton(this.galerieAlles)
        this.showAll()
    }

    onTattoos = () => {
        this.setActiveButton(this.galerieTattoos)
        this.filterItems('tattoos')
    }

    onPiercings = () => {
        this.setActiveButton(this.galeriePiercings)
        this.filterItems('piercings')
    }

    onHaar = () => {
        this.setActiveButton(this.galerieHaar)
        this.filterItems('haar')
    }

    setActiveButton(activeButton) {
        this.navButtons.forEach(button => {
            if (button) {
                button.classList.remove(this.stateClasses.isActive)
            }
        })
        activeButton?.classList.add(this.stateClasses.isActive)
    }

    showAll() {
        this.galerieItems.forEach(item => {
            item.classList.remove(this.stateClasses.isHidden)
        })
    }

    filterItems(category) {
        this.galerieItems.forEach(item => {
            const itemCategory = item.dataset.category
            if (itemCategory === category) {
                item.classList.remove(this.stateClasses.isHidden)
            } else {
                item.classList.add(this.stateClasses.isHidden)
            }
        })
    }

    bindEvents() {
        this.galerieAlles?.addEventListener('click', this.onAlles)
        this.galerieTattoos?.addEventListener('click', this.onTattoos)
        this.galeriePiercings?.addEventListener('click', this.onPiercings)
        this.galerieHaar?.addEventListener('click', this.onHaar)
    }
}

export default GalerieNav;
