async function classifyComplaint() {
    const complaintInput = document.getElementById('complaint-input');
    const classifyBtn = document.getElementById('classify-btn');
    const resultsSection = document.getElementById('results-section');
    const errorMessage = document.getElementById('error-message');
    const categoriesContainer = document.getElementById('categories-container');
    const replyText = document.getElementById('reply-text');
    const btnText = classifyBtn.querySelector('.btn-text');
    const btnLoader = classifyBtn.querySelector('.btn-loader');

    const complaint = complaintInput.value.trim();

    if (!complaint) {
        showError('Please enter a complaint before classifying.');
        return;
    }

    resultsSection.style.display = 'none';
    errorMessage.style.display = 'none';
    if (replyText) {
        replyText.textContent = '';
    }

    classifyBtn.disabled = true;
    btnText.style.display = 'none';
    btnLoader.style.display = 'inline';

    try {
        const response = await fetch('/classify', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ complaint: complaint })
        });

        if (!response.ok) {
            throw new Error(`Server error: ${response.status}`);
        }

        const data = await response.json();
        
        if (data.error) {
            throw new Error(data.error);
        }

        displayResults(data.categories, data.reply);

    } catch (error) {
        console.error('Error:', error);
        showError(`Failed to classify complaint: ${error.message}. Make sure the server is running.`);
    } finally {
        classifyBtn.disabled = false;
        btnText.style.display = 'inline';
        btnLoader.style.display = 'none';
    }
}

function displayResults(categories, reply) {
    const resultsSection = document.getElementById('results-section');
    const categoriesContainer = document.getElementById('categories-container');
    const replyText = document.getElementById('reply-text');

    if (!categories || categories.length === 0) {
        showError('No categories found for this complaint.');
        return;
    }

    categoriesContainer.innerHTML = '';

    categories.forEach(category => {
        const categoryCard = document.createElement('div');
        const colorClass = getCategoryColorClass(category);
        categoryCard.className = `category-card ${colorClass}`;
        categoryCard.textContent = category;
        categoriesContainer.appendChild(categoryCard);
    });

    if (replyText) {
        replyText.textContent = reply || 'Thanks for your message. We are reviewing your issue.';
    }

    resultsSection.style.display = 'block';

    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function showError(message) {
    const errorMessage = document.getElementById('error-message');
    errorMessage.textContent = message;
    errorMessage.style.display = 'block';
}

document.getElementById('complaint-input').addEventListener('keydown', function(e) {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        classifyComplaint();
    }
});

function getCategoryColorClass(category) {
    const name = category.toLowerCase();
    if (name.includes('website') || name.includes('tech')) {
        return 'category-website';
    }
    if (name.includes('payment') || name.includes('refund') || name.includes('billing')) {
        return 'category-payment';
    }
    if (name.includes('delivery') || name.includes('shipping')) {
        return 'category-delivery';
    }
    if (name.includes('order')) {
        return 'category-order';
    }
    if (name.includes('account')) {
        return 'category-account';
    }
    if (name.includes('product')) {
        return 'category-product';
    }
    return 'category-neutral';
}

