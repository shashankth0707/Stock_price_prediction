// Stock Prediction App - Interactive Features

document.addEventListener('DOMContentLoaded', function() {
    // Set default dates when page loads
    setDefaultDates();
    
    // Event listener for form submission
    const form = document.getElementById('prediction-form');
    if (form) {
        form.addEventListener('submit', handleFormSubmit);
    }
    
    // Event listener for stock info button
    const infoBtn = document.getElementById('info-btn');
    if (infoBtn) {
        infoBtn.addEventListener('click', fetchStockInfo);
    }
    
    // Event listener for symbol input (fetch info on blur)
    const symbolInput = document.getElementById('symbol');
    if (symbolInput) {
        symbolInput.addEventListener('blur', function() {
            if (this.value.trim().length > 0) {
                fetchStockInfo();
            }
        });
    }
});

/**
 * Set default date values for the form
 */
function setDefaultDates() {
    const today = new Date();
    const endDateInput = document.getElementById('end_date');
    
    // Set end date to yesterday
    const endDate = new Date(today);
    endDate.setDate(today.getDate() - 1);
    if (endDateInput) {
        endDateInput.value = formatDate(endDate);
        endDateInput.max = formatDate(endDate); // Can't select future dates
    }
    
    // Set start date to 1 year before end date
    const startDate = new Date(endDate);
    startDate.setFullYear(startDate.getFullYear() - 1);
    const startDateInput = document.getElementById('start_date');
    if (startDateInput) {
        startDateInput.value = formatDate(startDate);
    }
}

/**
 * Format date as YYYY-MM-DD for input fields
 */
function formatDate(date) {
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    return `${year}-${month}-${day}`;
}

/**
 * Handle form submission with loading indicators
 */
function handleFormSubmit(event) {
    // Show loading UI
    const submitBtn = document.getElementById('predict-btn');
    const btnText = document.getElementById('btn-text');
    const spinner = document.getElementById('spinner');
    
    if (submitBtn && btnText && spinner) {
        btnText.textContent = 'Processing...';
        spinner.classList.remove('d-none');
        submitBtn.disabled = true;
    }
    
    // Form will submit normally
}

/**
 * Fetch stock information from API endpoint
 */
function fetchStockInfo() {
    const symbolInput = document.getElementById('symbol');
    const stockInfoDiv = document.getElementById('stock-info');
    const stockName = document.querySelector('.stock-name');
    const stockDetails = document.querySelector('.stock-details');
    
    if (!symbolInput || !stockInfoDiv || !stockName || !stockDetails) return;
    
    const symbol = symbolInput.value.trim().toUpperCase();
    if (!symbol) return;
    
    // Show loading state
    stockInfoDiv.classList.remove('d-none');
    stockName.textContent = 'Loading...';
    stockDetails.innerHTML = '';
    
    // Fetch from API
    fetch(`/api/stock_info/${symbol}`)
        .then(response => {
            if (!response.ok) {
                throw new Error('Stock not found');
            }
            return response.json();
        })
        .then(data => {
            if (data.error) {
                throw new Error(data.error);
            }
            
            // Update UI with stock info
            stockName.textContent = `${data.name} (${symbol})`;
            
            let detailsHTML = '';
            if (data.sector !== 'N/A') detailsHTML += `<div>Sector: ${data.sector}</div>`;
            if (data.industry !== 'N/A') detailsHTML += `<div>Industry: ${data.industry}</div>`;
            
            // Format market cap
            if (data.market_cap !== 'N/A') {
                const marketCap = formatLargeNumber(data.market_cap);
                detailsHTML += `<div>Market Cap: ${marketCap}</div>`;
            }
            
            // Add PE ratio if available
            if (data.pe_ratio !== 'N/A') {
                detailsHTML += `<div>P/E Ratio: ${Number(data.pe_ratio).toFixed(2)}</div>`;
            }
            
            // Add 52-week range
            if (data.fifty_two_week_low !== 'N/A' && data.fifty_two_week_high !== 'N/A') {
                detailsHTML += `<div>52-Week Range: $${Number(data.fifty_two_week_low).toFixed(2)} - $${Number(data.fifty_two_week_high).toFixed(2)}</div>`;
            }
            
            stockDetails.innerHTML = detailsHTML;
        })
        .catch(error => {
            // Show error in UI
            stockName.textContent = 'Stock Information Not Found';
            stockDetails.innerHTML = `<div class="text-danger">${error.message || 'Could not retrieve stock information'}</div>`;
        });
}

/**
 * Format large numbers with K/M/B suffix
 */
function formatLargeNumber(num) {
    if (num === null || num === undefined || isNaN(num)) return 'N/A';
    
    if (num >= 1_000_000_000) {
        return `$${(num / 1_000_000_000).toFixed(2)}B`;
    } else if (num >= 1_000_000) {
        return `$${(num / 1_000_000).toFixed(2)}M`;
    } else if (num >= 1_000) {
        return `$${(num / 1_000).toFixed(2)}K`;
    }
    
    return `$${num.toFixed(2)}`;
}

/**
 * Validate date range selection
 */
function validateDateRange() {
    const startDateInput = document.getElementById('start_date');
    const endDateInput = document.getElementById('end_date');
    
    if (!startDateInput || !endDateInput) return true;
    
    const startDate = new Date(startDateInput.value);
    const endDate = new Date(endDateInput.value);
    
    // Ensure end date is after start date
    if (endDate <= startDate) {
        alert('End date must be after start date');
        return false;
    }
    
    // Calculate date difference in days
    const diffTime = Math.abs(endDate - startDate);
    const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));
    
    // Ensure date range is at least 60 days
    if (diffDays < 60) {
        alert('Please select a date range of at least 60 days for better predictions');
        return false;
    }
    
    return true;
}