/* ============================================
   PLAYER CARD - JAVASCRIPT UTILITIES
   ============================================ */

/**
 * Télécharge une carte joueur en PNG
 * @param {string} cardSelector - Sélecteur CSS de la carte à télécharger
 * @param {string} playerName - Nom du joueur pour le nom du fichier
 */
function downloadPlayerCard(cardSelector, playerName = 'player-card') {
    const element = document.querySelector(cardSelector);
    if (!element) {
        console.error('Card element not found:', cardSelector);
        return;
    }

    // Charger html2canvas si pas déjà présent
    if (typeof html2canvas === 'undefined') {
        const script = document.createElement('script');
        script.src = 'https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js';
        script.onload = () => performDownload(element, playerName);
        document.head.appendChild(script);
    } else {
        performDownload(element, playerName);
    }
}

function performDownload(element, playerName) {
    // Créer un bouton virtuel pour feedback
    const button = event?.target;
    if (button) {
        button.disabled = true;
        button.style.opacity = '0.6';
    }

    html2canvas(element, {
        backgroundColor: null,
        scale: 2,
        logging: false,
        useCORS: true,
        allowTaint: true,
        imageTimeout: 0
    }).then(canvas => {
        const link = document.createElement('a');
        link.href = canvas.toDataURL('image/png');
        link.download = `${playerName}-card-${Date.now()}.png`;
        link.click();

        // Reset button
        if (button) {
            button.disabled = false;
            button.style.opacity = '1';
        }
    }).catch(error => {
        console.error('Erreur lors du téléchargement:', error);
        if (button) {
            button.disabled = false;
            button.style.opacity = '1';
            alert('Erreur lors du téléchargement de la carte');
        }
    });
}

/**
 * Initialiser tous les boutons de téléchargement sur la page
 */
document.addEventListener('DOMContentLoaded', function() {
    // Charger html2canvas au démarrage
    if (typeof html2canvas === 'undefined') {
        const script = document.createElement('script');
        script.src = 'https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js';
        document.head.appendChild(script);
    }

    // Gérer tous les boutons avec l'attribut data-download-card
    document.querySelectorAll('[data-download-card]').forEach(btn => {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            const cardSelector = this.dataset.downloadCard;
            const cardElement = document.querySelector(cardSelector);
            
            if (!cardElement) {
                console.error('Card not found:', cardSelector);
                return;
            }

            // Extraire le nom du joueur si disponible
            const playerName = this.dataset.playerName || 'player-card';
            
            this.disabled = true;
            this.style.opacity = '0.6';

            html2canvas(cardElement, {
                backgroundColor: null,
                scale: 2,
                logging: false,
                useCORS: true,
                allowTaint: true,
                imageTimeout: 0
            }).then(canvas => {
                const link = document.createElement('a');
                link.href = canvas.toDataURL('image/png');
                link.download = `${playerName}-card.png`;
                link.click();

                this.disabled = false;
                this.style.opacity = '1';
            }).catch(error => {
                console.error('Erreur:', error);
                this.disabled = false;
                this.style.opacity = '1';
                alert('Erreur lors du téléchargement de la carte');
            });
        });
    });
});

/**
 * Copier une carte joueur dans le presse-papiers (image)
 */
function copyPlayerCardToClipboard(cardSelector) {
    const element = document.querySelector(cardSelector);
    if (!element) {
        console.error('Card element not found:', cardSelector);
        return;
    }

    if (typeof html2canvas === 'undefined') {
        const script = document.createElement('script');
        script.src = 'https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js';
        script.onload = () => performCopy(element);
        document.head.appendChild(script);
    } else {
        performCopy(element);
    }
}

function performCopy(element) {
    html2canvas(element, {
        backgroundColor: null,
        scale: 2,
        logging: false,
        useCORS: true,
        allowTaint: true
    }).then(canvas => {
        canvas.toBlob(blob => {
            const item = new ClipboardItem({ 'image/png': blob });
            navigator.clipboard.write([item]).then(() => {
                alert('Carte copiée dans le presse-papiers!');
            }).catch(err => {
                console.error('Erreur lors de la copie:', err);
            });
        });
    }).catch(error => {
        console.error('Erreur:', error);
    });
}
