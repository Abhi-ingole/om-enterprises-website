document.addEventListener('DOMContentLoaded', () => {
    // --- Elements ---
    const paintables = document.querySelectorAll('.paintable');
    const displaySelected = document.getElementById('selected-name');
    const colorInput = document.getElementById('color-picker');
    const btnApply = document.getElementById('btn-apply');
    const btnReset = document.getElementById('btn-reset');
    const quickBtns = document.querySelectorAll('.quick-btn');
    const btnPng = document.getElementById('btn-download-png');
    const btnSvg = document.getElementById('btn-export-svg');

    let currentSelection = null;

    // --- 1. Selection Logic ---
    paintables.forEach(el => {
        el.addEventListener('click', (e) => {
            // Deselect old
            paintables.forEach(p => p.classList.remove('selected'));
            
            // Select new
            const target = e.target;
            target.classList.add('selected');
            currentSelection = target;

            // Update Text Label
            displaySelected.textContent = target.getAttribute('data-name');

            // Update Color Picker to match current color of item
            const currentColor = target.getAttribute('fill');
            colorInput.value = currentColor;
        });
    });

    // --- 2. Apply Colour Logic ---
    btnApply.addEventListener('click', () => {
        if (currentSelection) {
            const hex = colorInput.value;
            applyColorToSelection(hex);
        } else {
            alert("Please click a part of the room (e.g. Wall, Sofa) first.");
        }
    });

    function applyColorToSelection(hex) {
        if(!currentSelection) return;
        
        currentSelection.setAttribute('fill', hex);

        // ** PRO FEATURE: Auto-Shading **
        // If Back Wall changes, update Side Wall (Darker)
        if (currentSelection.id === 'wall-back') {
            const darkHex = shadeColor(hex, -20); // Darken by 20%
            const sideWall = document.getElementById('wall-side');
            if(sideWall) sideWall.setAttribute('fill', darkHex);
        }
        // If Side Wall changes, update Back Wall (Lighter)
        if (currentSelection.id === 'wall-side') {
            const lightHex = shadeColor(hex, 20); // Lighten by 20%
            const backWall = document.getElementById('wall-back');
            if(backWall) backWall.setAttribute('fill', lightHex);
        }
    }

    // --- 3. Quick Colour Buttons ---
    quickBtns.forEach(btn => {
        btn.addEventListener('click', (e) => {
            const hex = e.target.getAttribute('data-hex');
            colorInput.value = hex;
            if (currentSelection) {
                applyColorToSelection(hex);
            }
        });
    });

    // --- 4. Presets ---
    window.applyPreset = function(type) {
        const presets = {
            'serene': { 'wall-back': '#e3f2fd', 'wall-side': '#bbdefb', 'sofa-main': '#607d8b', 'sofa-back': '#455a64', 'rug': '#ffe0b2', 'floor': '#fff3e0' },
            'vibrant': { 'wall-back': '#ffecb3', 'wall-side': '#ffe082', 'sofa-main': '#ff7043', 'sofa-back': '#f4511e', 'rug': '#b2dfdb', 'floor': '#fff8e1' },
            'earthy': { 'wall-back': '#efebe9', 'wall-side': '#d7ccc8', 'sofa-main': '#8d6e63', 'sofa-back': '#5d4037', 'rug': '#a1887f', 'floor': '#d7ccc8' }
        };

        const set = presets[type];
        if (set) {
            for (const [id, color] of Object.entries(set)) {
                const el = document.getElementById(id);
                if (el) el.setAttribute('fill', color);
            }
        }
    }

    // --- 5. Reset ---
    btnReset.addEventListener('click', () => {
        location.reload(); 
    });

    // --- 6. Export Functions ---
    // Download PNG
    btnPng.addEventListener('click', () => {
        const svg = document.getElementById('room-svg');
        const serializer = new XMLSerializer();
        const svgStr = serializer.serializeToString(svg);
        const img = new Image();
        img.src = 'data:image/svg+xml;base64,' + window.btoa(svgStr);

        img.onload = function() {
            const canvas = document.createElement('canvas');
            canvas.width = 800;
            canvas.height = 600;
            const ctx = canvas.getContext('2d');
            ctx.fillStyle = "white"; 
            ctx.fillRect(0,0,canvas.width,canvas.height);
            ctx.drawImage(img, 0, 0);
            
            const a = document.createElement('a');
            a.download = 'living-room-design.png';
            a.href = canvas.toDataURL('image/png');
            a.click();
        };
    });

    // Export SVG Code
    btnSvg.addEventListener('click', () => {
        const svg = document.getElementById('room-svg');
        const serializer = new XMLSerializer();
        const svgBlob = new Blob([serializer.serializeToString(svg)], {type: "image/svg+xml;charset=utf-8"});
        const svgUrl = URL.createObjectURL(svgBlob);
        const a = document.createElement('a');
        a.href = svgUrl;
        a.download = 'room-layout.svg';
        a.click();
    });

    // --- Helper: Darken/Lighten Color ---
    function shadeColor(color, percent) {
        var R = parseInt(color.substring(1,3),16);
        var G = parseInt(color.substring(3,5),16);
        var B = parseInt(color.substring(5,7),16);

        R = parseInt(R * (100 + percent) / 100);
        G = parseInt(G * (100 + percent) / 100);
        B = parseInt(B * (100 + percent) / 100);

        R = (R<255)?R:255;  
        G = (G<255)?G:255;  
        B = (B<255)?B:255;  
        
        R = Math.round(R);
        G = Math.round(G);
        B = Math.round(B);

        var RR = ((R.toString(16).length==1)?"0"+R.toString(16):R.toString(16));
        var GG = ((G.toString(16).length==1)?"0"+G.toString(16):G.toString(16));
        var BB = ((B.toString(16).length==1)?"0"+B.toString(16):B.toString(16));

        return "#"+RR+GG+BB;
    }
});
// 1. Filter Functionality
function filterColors(category) {
    const cards = document.querySelectorAll('.color-card');
    const buttons = document.querySelectorAll('.filter-btn');

    // Update active button state
    buttons.forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');

    // Show/Hide cards
    cards.forEach(card => {
        if (category === 'all' || card.getAttribute('data-category') === category) {
            card.style.display = 'block';
        } else {
            card.style.display = 'none';
        }
    });
}

// 2. Copy Color Functionality
function copyColor(hex, name) {
    navigator.clipboard.writeText(hex).then(() => {
        showToast(`Copied ${name} (${hex})`);
    });
}

// 3. Toast Notification
function showToast(message) {
    const toast = document.getElementById("copy-toast");
    toast.textContent = message;
    toast.className = "show";
    setTimeout(function(){ toast.className = toast.className.replace("show", ""); }, 3000);
}