// ==================== CONFIGURATION ====================
const API_URL = 'http://localhost:5000/api';

// ==================== STATE MANAGEMENT ====================
let currentUser = null;
let isNewUser = false;

// ==================== UTILITY FUNCTIONS ====================
function showToast(message, type = 'success') {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.className = `toast ${type} show`;

    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

async function apiRequest(endpoint, options = {}) {
    try {
        const response = await fetch(`${API_URL}${endpoint}`, {
            ...options,
            credentials: 'include',
            headers: {
                'Content-Type': 'application/json',
                ...options.headers,
            },
        });

        const data = await response.json();

        if (!response.ok) {
            // Handle authentication errors
            if (response.status === 401) {
                currentUser = null;
                showToast('Session expired. Please login again.', 'error');
                showAuthContainer(true);
                showLandingPage(false);
                document.getElementById('loginForm').style.display = 'block';
                document.getElementById('registerForm').style.display = 'none';
            }
            throw new Error(data.error || 'Request failed');
        }

        return data;
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

// ==================== AUTH FUNCTIONS ====================
async function login(username, password) {
    try {
        const data = await apiRequest('/login', {
            method: 'POST',
            body: JSON.stringify({ username, password }),
        });

        currentUser = data.user;
        isNewUser = false; // Returning user
        showLandingPage(false);
        showAuthContainer(false);
        showToast('Welcome back! 🎉', 'success');
        loadDashboard();
    } catch (error) {
        showToast(error.message, 'error');
    }
}

async function register(formData) {
    try {
        const data = await apiRequest('/register', {
            method: 'POST',
            body: JSON.stringify(formData),
        });

        currentUser = data.user;
        isNewUser = true; // New user
        showLandingPage(false);
        showAuthContainer(false);
        showToast('Account created successfully! 🎉', 'success');
        loadDashboard();
    } catch (error) {
        showToast(error.message, 'error');
    }
}

async function logout() {
    try {
        await apiRequest('/logout', { method: 'POST' });
        currentUser = null;
        isNewUser = false;
        showAuthContainer(false);
        showLandingPage(true);
        showToast('Logged out successfully', 'success');
    } catch (error) {
        showToast(error.message, 'error');
    }
}

function showLandingPage(show) {
    document.getElementById('landingPage').style.display = show ? 'block' : 'none';
    if (show) {
        // When showing landing page, hide auth and app
        document.getElementById('authContainer').style.display = 'none';
        document.getElementById('appContainer').style.display = 'none';
        // Show login button, hide logout button
        document.getElementById('navLoginBtn').style.display = 'flex';
        document.getElementById('navLogoutBtn').style.display = 'none';
    } else {
        // When hiding landing page, show logout button, hide login button
        document.getElementById('navLoginBtn').style.display = 'none';
        document.getElementById('navLogoutBtn').style.display = 'flex';
    }
}

function showAuthContainer(show) {
    document.getElementById('authContainer').style.display = show ? 'flex' : 'none';
    document.getElementById('appContainer').style.display = show ? 'none' : 'flex';
    // Always hide landing page when showing auth or app
    document.getElementById('landingPage').style.display = 'none';
}

// ==================== DASHBOARD FUNCTIONS ====================
async function loadDashboard() {
    try {
        // Update user name and greeting
        if (currentUser) {
            const userName = currentUser.fullName || currentUser.username;
            document.getElementById('userName').textContent = userName;

            // Set personalized greeting based on user status
            const welcomeTitle = document.getElementById('welcomeTitle');
            const welcomeMessage = document.getElementById('welcomeMessage');
            const userGreeting = document.getElementById('userGreeting');

            if (isNewUser) {
                welcomeTitle.textContent = `Hi, Welcome to FitTracker! 👋`;
                welcomeMessage.textContent = `Great to have you here, ${userName.split(' ')[0]}! Let's start your fitness journey together. Choose what you'd like to do today.`;
                userGreeting.textContent = 'New Member';
            } else {
                welcomeTitle.textContent = `Welcome back, ${userName.split(' ')[0]}! How you doing? 💪`;
                welcomeMessage.textContent = `Ready to crush your goals today? Let's keep that momentum going!`;
                userGreeting.textContent = 'Welcome Back';
            }
        }

        // Load dashboard data
        const dashboardData = await apiRequest('/dashboard');

        // Update quick stats on dashboard
        document.getElementById('quickAttendanceCount').textContent = dashboardData.totalAttendance || 0;
        document.getElementById('quickWorkoutCount').textContent = dashboardData.totalWorkouts || 0;

        // Load attendance stats
        const attStats = await apiRequest('/attendance/stats');
        document.getElementById('quickAttendancePercent').textContent = `${attStats.attendancePercentage || 0}%`;

        // Load workout stats
        const workoutStats = await apiRequest('/workouts/stats');
        document.getElementById('quickExerciseCount').textContent = workoutStats.uniqueExercises || 0;

    } catch (error) {
        console.error('Dashboard load error:', error);
        // Set default values on error
        document.getElementById('quickAttendanceCount').textContent = '0';
        document.getElementById('quickWorkoutCount').textContent = '0';
        document.getElementById('quickAttendancePercent').textContent = '0%';
        document.getElementById('quickExerciseCount').textContent = '0';
    }
}

// ==================== ATTENDANCE FUNCTIONS ====================
async function markAttendance() {
    try {
        const data = await apiRequest('/attendance/mark', { method: 'POST' });
        showToast('✅ Attendance marked successfully!', 'success');
        loadAttendanceData();
        loadDashboard();
    } catch (error) {
        showToast(error.message, 'error');
    }
}

async function loadAttendanceData() {
    try {
        // Load stats
        const stats = await apiRequest('/attendance/stats');

        document.getElementById('attTotalDays').textContent = stats.totalDays;
        document.getElementById('attLast30Days').textContent = stats.last30Days;
        document.getElementById('attMissedDays').textContent = stats.missedDays;
        document.getElementById('attPercentage').textContent = `${stats.attendancePercentage}%`;

        // Load history
        const history = await apiRequest('/attendance/history?limit=10');
        displayAttendanceHistory(history.history);

    } catch (error) {
        console.error('Attendance load error:', error);
        showToast('Failed to load attendance data', 'error');
    }
}

function displayAttendanceHistory(history) {
    const container = document.getElementById('attendanceHistoryList');

    if (!history || history.length === 0) {
        container.innerHTML = '<p class="empty-state">No attendance records yet</p>';
        return;
    }

    container.innerHTML = history.map(record => `
        <div class="history-item">
            <div>
                <strong>${formatDate(record.date)}</strong>
                <p class="workout-details">Checked in at ${record.time}</p>
            </div>
            <span class="badge success">✓</span>
        </div>
    `).join('');
}

// ==================== WORKOUT FUNCTIONS ====================
async function logWorkout(workoutData) {
    try {
        await apiRequest('/workouts/log', {
            method: 'POST',
            body: JSON.stringify(workoutData),
        });

        showToast('💪 Workout logged successfully!', 'success');
        loadWorkoutData();
        loadDashboard();

        // Reset form
        document.getElementById('workoutForm').reset();
    } catch (error) {
        showToast(error.message, 'error');
    }
}

async function loadWorkoutData() {
    try {
        // Load stats
        const stats = await apiRequest('/workouts/stats');

        document.getElementById('workoutTotalWorkouts').textContent = stats.totalWorkouts;
        document.getElementById('workoutUniqueExercises').textContent = stats.uniqueExercises;
        document.getElementById('workoutMostCommon').textContent = stats.mostCommonWorkout;

        // Load history
        const history = await apiRequest('/workouts/history?limit=10');
        displayWorkoutHistory(history.history);

    } catch (error) {
        console.error('Workout load error:', error);
        showToast('Failed to load workout data', 'error');
    }
}

function displayWorkoutHistory(history) {
    const container = document.getElementById('workoutHistoryList');

    if (!history || history.length === 0) {
        container.innerHTML = '<p class="empty-state">No workouts logged yet</p>';
        return;
    }

    container.innerHTML = history.map(workout => `
        <div class="workout-item">
            <div class="workout-info">
                <h4>${workout.workoutName}</h4>
                <p class="workout-details">${workout.sets} sets × ${workout.reps} reps</p>
            </div>
            <div style="text-align: right;">
                <span class="workout-date">${formatDate(workout.date)}</span>
                <p class="workout-details">${workout.time}</p>
            </div>
        </div>
    `).join('');
}

// ==================== DIET FUNCTIONS ====================
async function calculateDiet(dietData) {
    try {
        const result = await apiRequest('/diet/calculate', {
            method: 'POST',
            body: JSON.stringify(dietData),
        });

        displayDietResults(result);
        showToast('🍽️ Diet plan calculated!', 'success');
    } catch (error) {
        showToast(error.message, 'error');
    }
}

function displayDietResults(data) {
    const resultsCard = document.getElementById('dietResultsCard');
    resultsCard.style.display = 'block';

    document.getElementById('dietBMR').textContent = `${data.bmr} cal/day`;
    document.getElementById('dietCalories').textContent = `${data.dailyCalories} cal/day`;
    document.getElementById('dietProtein').textContent = `${data.macros.protein}g`;
    document.getElementById('dietCarbs').textContent = `${data.macros.carbs}g`;
    document.getElementById('dietFat').textContent = `${data.macros.fat}g`;

    // Update quick stats on dashboard
    document.getElementById('quickCalories').textContent = data.dailyCalories;
    document.getElementById('quickProtein').textContent = `${data.macros.protein}g`;

    // Scroll to results
    resultsCard.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// ==================== NAVIGATION ====================
function showPage(pageName) {
    // Update pages
    document.querySelectorAll('.page').forEach(page => {
        page.classList.remove('active');
    });
    document.getElementById(`${pageName}Page`).classList.add('active');

    // Load page data
    switch (pageName) {
        case 'dashboard':
            loadDashboard();
            break;
        case 'attendance':
            loadAttendanceData();
            break;
        case 'workouts':
            loadWorkoutData();
            break;
    }
}

// ==================== HELPER FUNCTIONS ====================
function formatDate(dateString) {
    const date = new Date(dateString);
    const options = { year: 'numeric', month: 'short', day: 'numeric' };
    return date.toLocaleDateString('en-US', options);
}

// ==================== EVENT LISTENERS ====================
document.addEventListener('DOMContentLoaded', () => {
    // Landing page buttons
    document.getElementById('getStartedBtn')?.addEventListener('click', () => {
        showLandingPage(false);
        showAuthContainer(true);
        document.getElementById('registerForm').style.display = 'block';
        document.getElementById('loginForm').style.display = 'none';
    });

    document.getElementById('learnMoreBtn')?.addEventListener('click', () => {
        document.getElementById('whySection').scrollIntoView({ behavior: 'smooth' });
    });

    document.getElementById('joinNowBtn')?.addEventListener('click', () => {
        showLandingPage(false);
        showAuthContainer(true);
        document.getElementById('registerForm').style.display = 'block';
        document.getElementById('loginForm').style.display = 'none';
    });

    // View Dashboard button - show login
    document.getElementById('viewDashboardBtn')?.addEventListener('click', () => {
        showLandingPage(false);
        showAuthContainer(true);
        document.getElementById('loginForm').style.display = 'block';
        document.getElementById('registerForm').style.display = 'none';
    });

    // Auth form switching
    document.getElementById('showRegister')?.addEventListener('click', (e) => {
        e.preventDefault();
        document.getElementById('loginForm').style.display = 'none';
        document.getElementById('registerForm').style.display = 'block';
    });

    document.getElementById('showLogin')?.addEventListener('click', (e) => {
        e.preventDefault();
        document.getElementById('registerForm').style.display = 'none';
        document.getElementById('loginForm').style.display = 'block';
    });

    // Login form
    document.getElementById('loginFormElement')?.addEventListener('submit', async (e) => {
        e.preventDefault();
        const formData = new FormData(e.target);
        await login(formData.get('username'), formData.get('password'));
    });

    // Register form
    document.getElementById('registerFormElement')?.addEventListener('submit', async (e) => {
        e.preventDefault();
        const formData = new FormData(e.target);
        await register({
            username: formData.get('username'),
            email: formData.get('email'),
            password: formData.get('password'),
            fullName: formData.get('fullName'),
        });
    });

    // Logout
    document.getElementById('logoutBtn')?.addEventListener('click', logout);

    // Feature cards navigation
    document.querySelectorAll('.main-feature-card').forEach(card => {
        card.addEventListener('click', () => {
            const feature = card.dataset.feature;
            showPage(feature);
        });
    });

    // Back buttons
    document.getElementById('backFromAttendance')?.addEventListener('click', () => {
        showPage('dashboard');
    });

    document.getElementById('backFromWorkouts')?.addEventListener('click', () => {
        showPage('dashboard');
    });

    document.getElementById('backFromDiet')?.addEventListener('click', () => {
        showPage('dashboard');
    });

    // Mark attendance
    document.getElementById('markAttendanceBtn')?.addEventListener('click', markAttendance);

    // Workout form
    document.getElementById('workoutForm')?.addEventListener('submit', async (e) => {
        e.preventDefault();
        const formData = new FormData(e.target);
        await logWorkout({
            workoutName: formData.get('workoutName'),
            sets: parseInt(formData.get('sets')),
            reps: parseInt(formData.get('reps')),
        });
    });

    // Diet form
    document.getElementById('dietForm')?.addEventListener('submit', async (e) => {
        e.preventDefault();
        const formData = new FormData(e.target);
        await calculateDiet({
            age: parseInt(formData.get('age')),
            weight: parseFloat(formData.get('weight')),
            height: parseFloat(formData.get('height')),
            gender: formData.get('gender'),
            activityLevel: formData.get('activityLevel'),
            goal: formData.get('goal'),
        });
    });

    // Modern navbar navigation
    document.querySelectorAll('.nav-item').forEach(item => {
        item.addEventListener('click', (e) => {
            e.preventDefault();
            const page = item.dataset.nav;

            // If user is logged in, navigate to the page
            if (currentUser) {
                if (page === 'home') {
                    showPage('dashboard');
                } else {
                    showPage(page);
                }

                // Update active state
                document.querySelectorAll('.nav-item').forEach(navItem => {
                    navItem.classList.remove('active');
                });
                item.classList.add('active');
            } else {
                // If not logged in, show login form
                showLandingPage(false);
                showAuthContainer(true);
                document.getElementById('loginForm').style.display = 'block';
                document.getElementById('registerForm').style.display = 'none';
            }
        });
    });

    // App navigation menu items
    document.querySelectorAll('.nav-item-app').forEach(item => {
        item.addEventListener('click', (e) => {
            e.preventDefault();
            const page = item.dataset.page;
            showPage(page);

            // Update active state
            document.querySelectorAll('.nav-item-app').forEach(navItem => {
                navItem.classList.remove('active');
            });
            item.classList.add('active');
        });
    });

    // Navbar logout button
    document.getElementById('navLogoutBtn')?.addEventListener('click', logout);

    // Navbar login button
    document.getElementById('navLoginBtn')?.addEventListener('click', () => {
        showLandingPage(false);
        showAuthContainer(true);
        document.getElementById('loginForm').style.display = 'block';
        document.getElementById('registerForm').style.display = 'none';
    });

    // Check if user is already logged in
    checkAuth();
});

async function checkAuth() {
    try {
        const user = await apiRequest('/user');
        currentUser = user;
        isNewUser = false; // Assume returning user if already logged in
        showLandingPage(false);
        showAuthContainer(false);
        loadDashboard();
    } catch (error) {
        // Not logged in or session expired - show landing page
        currentUser = null;
        showLandingPage(true);
        showAuthContainer(false);
        console.log('Not authenticated, showing landing page');
    }
}
