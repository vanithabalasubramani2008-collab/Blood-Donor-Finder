document.addEventListener('DOMContentLoaded', () => {
    // Mobile navigation menu toggle
    const menuToggle = document.getElementById('menuToggle');
    const navLinks = document.getElementById('navLinks');

    if (menuToggle && navLinks) {
        menuToggle.addEventListener('click', () => {
            navLinks.classList.toggle('active');
            
            // Hamburger animation if we want it
            const spans = menuToggle.querySelectorAll('span');
            if (navLinks.classList.contains('active')) {
                spans[0].style.transform = 'rotate(45deg) translate(6px, 6px)';
                spans[1].style.opacity = '0';
                spans[2].style.transform = 'rotate(-45deg) translate(6px, -6px)';
            } else {
                spans[0].style.transform = 'none';
                spans[1].style.opacity = '1';
                spans[2].style.transform = 'none';
            }
        });
    }

    // Auto-dismiss alert messages after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        const closeBtn = alert.querySelector('.alert-close');
        if (closeBtn) {
            closeBtn.addEventListener('click', () => {
                alert.style.opacity = '0';
                setTimeout(() => alert.remove(), 300);
            });
        }
        
        setTimeout(() => {
            if (alert.parentNode) {
                alert.style.transition = 'opacity 0.5s ease';
                alert.style.opacity = '0';
                setTimeout(() => alert.remove(), 500);
            }
        }, 5000);
    });

    // Registration Form Client-side Validation
    const registerForm = document.getElementById('registerForm');
    if (registerForm) {
        registerForm.addEventListener('submit', (e) => {
            let isValid = true;
            
            // Helper function to show/hide error
            const setError = (id, message, show) => {
                const errorDiv = document.getElementById(id);
                if (errorDiv) {
                    errorDiv.textContent = message;
                    errorDiv.style.display = show ? 'block' : 'none';
                }
                if (show) isValid = false;
            };

            // Reset all errors
            document.querySelectorAll('.error-message').forEach(err => err.style.display = 'none');

            // 1. Full Name
            const fullname = document.getElementById('fullname').value.trim();
            if (fullname === '') {
                setError('nameError', 'Full Name is required', true);
            }

            // 2. Age (18 to 60)
            const age = parseInt(document.getElementById('age').value);
            if (isNaN(age)) {
                setError('ageError', 'Age is required', true);
            } else if (age < 18 || age > 60) {
                setError('ageError', 'Age must be between 18 and 60 years', true);
            }

            // 3. Gender
            const gender = document.getElementById('gender').value;
            if (gender === '') {
                setError('genderError', 'Please select your gender', true);
            }

            // 4. Blood Group
            const bloodGroup = document.getElementById('blood_group').value;
            if (bloodGroup === '') {
                setError('bloodError', 'Please select blood group', true);
            }

            // 5. Phone Number (exactly 10 digits)
            const phone = document.getElementById('phone').value.trim();
            const phoneRegex = /^\d{10}$/;
            if (phone === '') {
                setError('phoneError', 'Phone Number is required', true);
            } else if (!phoneRegex.test(phone)) {
                setError('phoneError', 'Phone Number must contain exactly 10 digits', true);
            }

            // 6. Email Format
            const email = document.getElementById('email').value.trim();
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (email === '') {
                setError('emailError', 'Email address is required', true);
            } else if (!emailRegex.test(email)) {
                setError('emailError', 'Please enter a valid email address', true);
            }

            // 7. Password (min 8 chars)
            const password = document.getElementById('password').value;
            if (password === '') {
                setError('passwordError', 'Password is required', true);
            } else if (password.length < 8) {
                setError('passwordError', 'Password must be at least 8 characters long', true);
            }

            // 8. Confirm Password (must match)
            const confirmPassword = document.getElementById('confirm_password').value;
            if (confirmPassword === '') {
                setError('confirmPasswordError', 'Please confirm your password', true);
            } else if (password !== confirmPassword) {
                setError('confirmPasswordError', 'Passwords do not match', true);
            }

            // 9. City
            const city = document.getElementById('city').value.trim();
            if (city === '') {
                setError('cityError', 'City is required', true);
            }

            // 10. Address
            const address = document.getElementById('address').value.trim();
            if (address === '') {
                setError('addressError', 'Address is required', true);
            }

            if (!isValid) {
                e.preventDefault(); // Stop form submission
            }
        });
    }

    // Edit Donor Form Client-side Validation (similar but does not require password fields unless admin changes them)
    const editForm = document.getElementById('editForm');
    if (editForm) {
        editForm.addEventListener('submit', (e) => {
            let isValid = true;
            
            const setError = (id, message, show) => {
                const errorDiv = document.getElementById(id);
                if (errorDiv) {
                    errorDiv.textContent = message;
                    errorDiv.style.display = show ? 'block' : 'none';
                }
                if (show) isValid = false;
            };

            document.querySelectorAll('.error-message').forEach(err => err.style.display = 'none');

            // Full Name
            const fullname = document.getElementById('fullname').value.trim();
            if (fullname === '') {
                setError('nameError', 'Full Name is required', true);
            }

            // Age (18 to 60)
            const age = parseInt(document.getElementById('age').value);
            if (isNaN(age)) {
                setError('ageError', 'Age is required', true);
            } else if (age < 18 || age > 60) {
                setError('ageError', 'Age must be between 18 and 60 years', true);
            }

            // Phone Number (10 digits)
            const phone = document.getElementById('phone').value.trim();
            const phoneRegex = /^\d{10}$/;
            if (phone === '') {
                setError('phoneError', 'Phone Number is required', true);
            } else if (!phoneRegex.test(phone)) {
                setError('phoneError', 'Phone Number must contain exactly 10 digits', true);
            }

            // Email
            const email = document.getElementById('email').value.trim();
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (email === '') {
                setError('emailError', 'Email address is required', true);
            } else if (!emailRegex.test(email)) {
                setError('emailError', 'Please enter a valid email address', true);
            }

            // City
            const city = document.getElementById('city').value.trim();
            if (city === '') {
                setError('cityError', 'City is required', true);
            }

            // Address
            const address = document.getElementById('address').value.trim();
            if (address === '') {
                setError('addressError', 'Address is required', true);
            }

            if (!isValid) {
                e.preventDefault();
            }
        });
    }

    // Modal view functionalities (Admin panel detail viewing)
    const viewButtons = document.querySelectorAll('.btn-view-modal');
    const viewModal = document.getElementById('viewModal');
    const modalClose = document.getElementById('modalClose');

    if (viewButtons && viewModal && modalClose) {
        viewButtons.forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.preventDefault();
                
                // Fetch data attributes
                const name = btn.getAttribute('data-name');
                const blood = btn.getAttribute('data-blood');
                const age = btn.getAttribute('data-age');
                const gender = btn.getAttribute('data-gender');
                const phone = btn.getAttribute('data-phone');
                const email = btn.getAttribute('data-email');
                const city = btn.getAttribute('data-city');
                const address = btn.getAttribute('data-address');
                const lastDonation = btn.getAttribute('data-lastdonation') || 'Never';
                const availability = btn.getAttribute('data-availability');

                // Populate modal content
                document.getElementById('modalBloodGroup').textContent = blood;
                document.getElementById('modalName').textContent = name;
                document.getElementById('modalAge').textContent = age;
                document.getElementById('modalGender').textContent = gender;
                document.getElementById('modalPhone').textContent = phone;
                document.getElementById('modalEmail').textContent = email;
                document.getElementById('modalCity').textContent = city;
                document.getElementById('modalAddress').textContent = address;
                document.getElementById('modalLastDonation').textContent = lastDonation;
                
                const availVal = document.getElementById('modalAvailability');
                availVal.textContent = availability;
                availVal.className = 'modal-detail-value badge ' + 
                    (availability === 'Available' ? 'badge-available' : 'badge-unavailable');

                // Show modal
                viewModal.style.display = 'flex';
            });
        });

        modalClose.addEventListener('click', () => {
            viewModal.style.display = 'none';
        });

        // Close on click outside modal content
        window.addEventListener('click', (e) => {
            if (e.target === viewModal) {
                viewModal.style.display = 'none';
            }
        });
    }
});

// Delete confirmation dialog
function confirmDelete(donorId, donorName) {
    return confirm(`Are you sure you want to delete the donor account for "${donorName}" (ID: ${donorId})? This action cannot be undone.`);
}
