document.addEventListener('DOMContentLoaded', () => {
    console.log("Tracker Loaded for Meenatchi and Sivabharathi!");

    // Simple animation for new cards
    const cards = document.querySelectorAll('.update-card');
    cards.forEach((card, index) => {
        setTimeout(() => {
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, index * 100);
    });

    // Form Validation helper
    const form = document.querySelector('form');
    form.addEventListener('submit', (e) => {
        const user = document.querySelector('select[name="user_name"]').value;
        if(!user) {
            alert("Please select your name first!");
            e.preventDefault();
        }
    });
});