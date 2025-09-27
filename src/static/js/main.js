// Main JavaScript for Myntra Review Analyzer

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'))
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl)
    })

    // Product selection counter
    const checkboxes = document.querySelectorAll('.product-checkbox');
    const selectedCounter = document.getElementById('selected-counter');
    const analyzeButton = document.getElementById('analyze-button');
    
    if (checkboxes.length > 0 && selectedCounter) {
        checkboxes.forEach(checkbox => {
            checkbox.addEventListener('change', updateCounter);
        });
        
        function updateCounter() {
            const checkedCount = document.querySelectorAll('.product-checkbox:checked').length;
            selectedCounter.textContent = checkedCount;
            
            if (analyzeButton) {
                if (checkedCount > 0) {
                    analyzeButton.disabled = false;
                } else {
                    analyzeButton.disabled = true;
                }
            }
        }
        
        // Initial count
        updateCounter();
    }

    // Form validation
    const searchForm = document.getElementById('search-form');
    if (searchForm) {
        searchForm.addEventListener('submit', function(event) {
            if (!searchForm.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            
            searchForm.classList.add('was-validated');
        });
    }

    // Max reviews slider
    const maxReviewsSlider = document.getElementById('max-reviews-slider');
    const maxReviewsValue = document.getElementById('max-reviews-value');
    
    if (maxReviewsSlider && maxReviewsValue) {
        maxReviewsSlider.addEventListener('input', function() {
            maxReviewsValue.textContent = this.value;
        });
    }

    // Back to top button
    const backToTopBtn = document.getElementById('back-to-top');
    
    if (backToTopBtn) {
        window.addEventListener('scroll', function() {
            if (window.pageYOffset > 300) {
                backToTopBtn.classList.add('show');
            } else {
                backToTopBtn.classList.remove('show');
            }
        });
        
        backToTopBtn.addEventListener('click', function(e) {
            e.preventDefault();
            window.scrollTo({top: 0, behavior: 'smooth'});
        });
    }

    // Loading spinner
    const analyzeForm = document.getElementById('analyze-form');
    const loadingSpinner = document.getElementById('loading-spinner');
    
    if (analyzeForm && loadingSpinner) {
        analyzeForm.addEventListener('submit', function() {
            loadingSpinner.classList.remove('d-none');
        });
    }
});