// Function to update total price
function updateTotal() {
    let total = 0;
    const items = document.querySelectorAll('.cart-item');
    
    items.forEach(item => {
        const price = parseFloat(item.querySelector('.item-price').innerText.replace('$', ''));
        const quantity = parseInt(item.querySelector('.item-quantity').value);
        total += price * quantity;
    });

    document.getElementById('total-price').innerText = total.toFixed(2);
}

// Remove item function
function removeItem(event) {
    event.target.closest('.cart-item').remove();
    updateTotal();
}

// Event listeners for quantity changes and remove buttons
document.querySelectorAll('.item-quantity').forEach(input => {
    input.addEventListener('change', updateTotal);
});

document.querySelectorAll('.remove-item').forEach(button => {
    button.addEventListener('click', removeItem);
});

// Initial total price calculation
updateTotal();
