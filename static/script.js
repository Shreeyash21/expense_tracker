// Custom JavaScript for Expense Tracker Web App

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

    // Auto-hide alerts after 5 seconds
    setTimeout(function() {
        var alerts = document.querySelectorAll('.alert');
        alerts.forEach(function(alert) {
            var bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        });
    }, 5000);

    // Add fade-in animation to cards
    var cards = document.querySelectorAll('.card');
    cards.forEach(function(card, index) {
        card.style.animationDelay = (index * 0.1) + 's';
        card.classList.add('fade-in');
    });

    // Format currency inputs
    var currencyInputs = document.querySelectorAll('input[type="number"][step="0.01"]');
    currencyInputs.forEach(function(input) {
        input.addEventListener('blur', function() {
            if (this.value) {
                this.value = parseFloat(this.value).toFixed(2);
            }
        });
    });

    // Confirm delete actions
    var deleteLinks = document.querySelectorAll('a[href*="delete"]');
    deleteLinks.forEach(function(link) {
        link.addEventListener('click', function(e) {
            if (!confirm('Are you sure you want to delete this item? This action cannot be undone.')) {
                e.preventDefault();
            }
        });
    });

    // Form validation
    var forms = document.querySelectorAll('form');
    forms.forEach(function(form) {
        form.addEventListener('submit', function(e) {
            if (!form.checkValidity()) {
                e.preventDefault();
                e.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });

    // Auto-focus first input in forms
    var firstInput = document.querySelector('form input:not([type="hidden"]):not([readonly])');
    if (firstInput) {
        firstInput.focus();
    }

    // Smooth scrolling for anchor links
    var anchorLinks = document.querySelectorAll('a[href^="#"]');
    anchorLinks.forEach(function(link) {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            var target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Loading states for buttons
    var submitButtons = document.querySelectorAll('button[type="submit"]');
    submitButtons.forEach(function(button) {
        button.addEventListener('click', function() {
            var form = this.closest('form');
            if (form && form.checkValidity()) {
                this.innerHTML = '<span class="spinner-border spinner-border-sm me-2" role="status"></span>Processing...';
                this.disabled = true;
            }
        });
    });

    // Real-time search/filter functionality
    var searchInputs = document.querySelectorAll('input[type="search"]');
    searchInputs.forEach(function(input) {
        input.addEventListener('input', function() {
            var searchTerm = this.value.toLowerCase();
            var targetTable = document.querySelector('table tbody');
            
            if (targetTable) {
                var rows = targetTable.querySelectorAll('tr');
                rows.forEach(function(row) {
                    var text = row.textContent.toLowerCase();
                    if (text.includes(searchTerm)) {
                        row.style.display = '';
                    } else {
                        row.style.display = 'none';
                    }
                });
            }
        });
    });

    // Dynamic progress bar animations
    var progressBars = document.querySelectorAll('.progress-bar');
    progressBars.forEach(function(bar) {
        var width = bar.style.width;
        bar.style.width = '0%';
        setTimeout(function() {
            bar.style.width = width;
        }, 500);
    });

    // Category color coding
    var categoryBadges = document.querySelectorAll('.badge');
    categoryBadges.forEach(function(badge) {
        var category = badge.textContent.trim();
        switch(category) {
            case 'Food':
                badge.classList.remove('bg-secondary');
                badge.classList.add('bg-success');
                break;
            case 'Travel':
                badge.classList.remove('bg-secondary');
                badge.classList.add('bg-primary');
                break;
            case 'Shopping':
                badge.classList.remove('bg-secondary');
                badge.classList.add('bg-warning');
                break;
            case 'Bills':
                badge.classList.remove('bg-secondary');
                badge.classList.add('bg-danger');
                break;
            case 'Entertainment':
                badge.classList.remove('bg-secondary');
                badge.classList.add('bg-info');
                break;
            case 'Healthcare':
                badge.classList.remove('bg-secondary');
                badge.classList.add('bg-dark');
                break;
            default:
                // Keep default secondary color for 'Other'
                break;
        }
    });

    // Keyboard shortcuts
    document.addEventListener('keydown', function(e) {
        // Ctrl/Cmd + N for new expense
        if ((e.ctrlKey || e.metaKey) && e.key === 'n') {
            e.preventDefault();
            window.location.href = '/add_expense';
        }
        
        // Ctrl/Cmd + E for expenses list
        if ((e.ctrlKey || e.metaKey) && e.key === 'e') {
            e.preventDefault();
            window.location.href = '/expenses';
        }
        
        // Ctrl/Cmd + S for summary
        if ((e.ctrlKey || e.metaKey) && e.key === 's') {
            e.preventDefault();
            window.location.href = '/summary';
        }
        
        // Escape to go back/home
        if (e.key === 'Escape') {
            window.location.href = '/';
        }
    });

    // Mobile menu improvements
    var navbarToggler = document.querySelector('.navbar-toggler');
    if (navbarToggler) {
        navbarToggler.addEventListener('click', function() {
            var navbar = document.querySelector('.navbar-collapse');
            if (navbar.classList.contains('show')) {
                navbar.classList.add('animate__animated', 'animate__fadeOut');
            } else {
                navbar.classList.add('animate__animated', 'animate__fadeIn');
            }
        });
    }

    // Print functionality
    window.printPage = function() {
        window.print();
    };

    // Export functionality
    window.exportData = function(format) {
        if (format === 'csv') {
            window.location.href = '/export';
        }
    };

    // Quick stats update
    window.updateQuickStats = function() {
        // This function can be called to refresh dashboard stats
        fetch('/api/summary')
            .then(response => response.json())
            .then(data => {
                // Update dashboard stats if on dashboard page
                var totalExpenses = document.querySelector('[data-stat="total-expenses"]');
                var totalAmount = document.querySelector('[data-stat="total-amount"]');
                
                if (totalExpenses) {
                    totalExpenses.textContent = data.count;
                }
                if (totalAmount) {
                    totalAmount.textContent = '₹' + data.total.toFixed(2);
                }
            })
            .catch(error => console.error('Error updating stats:', error));
    };

    // Theme toggle (for future dark mode implementation)
    window.toggleTheme = function() {
        document.body.classList.toggle('dark-theme');
        localStorage.setItem('theme', document.body.classList.contains('dark-theme') ? 'dark' : 'light');
    };

    // Load saved theme
    var savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'dark') {
        document.body.classList.add('dark-theme');
    }

    // Utility functions
    window.formatCurrency = function(amount) {
        return '₹' + parseFloat(amount).toFixed(2);
    };

    window.formatDate = function(dateString) {
        var date = new Date(dateString);
        return date.toLocaleDateString('en-IN');
    };

    // Initialize any charts (if Chart.js is loaded)
    if (typeof Chart !== 'undefined') {
        initializeCharts();
    }

    console.log('Expense Tracker Web App initialized successfully!');
});

// Chart initialization function
function initializeCharts() {
    // Category pie chart
    var categoryChartCanvas = document.getElementById('categoryChart');
    if (categoryChartCanvas) {
        var ctx = categoryChartCanvas.getContext('2d');
        // Chart configuration would go here
    }

    // Monthly trend chart
    var trendChartCanvas = document.getElementById('trendChart');
    if (trendChartCanvas) {
        var ctx = trendChartCanvas.getContext('2d');
        // Chart configuration would go here
    }
}

// Service Worker registration (for PWA functionality)
if ('serviceWorker' in navigator) {
    window.addEventListener('load', function() {
        navigator.serviceWorker.register('/static/sw.js')
            .then(function(registration) {
                console.log('ServiceWorker registration successful');
            })
            .catch(function(error) {
                console.log('ServiceWorker registration failed');
            });
    });
}

// Error handling
window.addEventListener('error', function(e) {
    console.error('JavaScript error:', e.error);
    // Could send error reports to a logging service
});

// Performance monitoring
window.addEventListener('load', function() {
    setTimeout(function() {
        var perfData = performance.getEntriesByType('navigation')[0];
        console.log('Page load time:', perfData.loadEventEnd - perfData.loadEventStart, 'ms');
    }, 0);
});