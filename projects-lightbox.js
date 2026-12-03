document.addEventListener('DOMContentLoaded', () => {
    // 1. Get elements: Modal, Full Image, Close Button
    const modal = document.getElementById('imageModal');
    const fullImage = document.getElementById('fullImage');
    const closeBtn = document.getElementsByClassName('close-btn-lightbox')[0];
    const thumbnails = document.querySelectorAll('.clickable-thumbnail'); // Targets images with this class

    // 2. Add click handler to all thumbnails
    thumbnails.forEach(thumbnail => {
        thumbnail.addEventListener('click', () => {
            const imgSrc = thumbnail.getAttribute('data-img');
            
            fullImage.src = imgSrc; // Load the image source
            modal.style.display = 'block'; // Open the modal
        });
    });

    // 3. Close handlers (X button and outside click)
    closeBtn.onclick = function() {
        modal.style.display = 'none';
    }

    window.onclick = function(event) {
        if (event.target == modal) {
            modal.style.display = 'none';
        }
    }
});