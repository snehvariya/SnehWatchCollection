console.log("Premium SnehWatchCollection Loaded.");

// AUTOMATIC WATCH - SMOOTH SWEEPING FUNCTIONALITY
function updateLiveClock() {
    const secondHand = document.getElementById('secHand');
    const minHand = document.getElementById('minHand');
    const hourHand = document.getElementById('hourHand');

    if (!secondHand || !minHand || !hourHand) return;

    const now = new Date();
    
    // Smoothness ke liye Milliseconds add kiya
    const ms = now.getMilliseconds();
    const seconds = now.getSeconds();
    const mins = now.getMinutes();
    const hours = now.getHours();

    // Seconds ki degree nikalna (Seconds + Milliseconds)
    const secondsDegrees = (((seconds + (ms / 1000)) / 60) * 360) + 90; 
    secondHand.style.transform = `translateY(-50%) rotate(${secondsDegrees}deg)`;

    // Minutes ki degree nikalna (Minutes + Seconds)
    const minsDegrees = (((mins + (seconds / 60)) / 60) * 360) + 90;
    minHand.style.transform = `translateY(-50%) rotate(${minsDegrees}deg)`;

    // Hours ki degree nikalna (Hours + Minutes)
    const hoursDegrees = (((hours % 12 + (mins / 60)) / 12) * 360) + 90;
    hourHand.style.transform = `translateY(-50%) rotate(${hoursDegrees}deg)`;

    // RequestAnimationFrame se continuously aur bilkul smooth chalega (No lag)
    requestAnimationFrame(updateLiveClock);
}

// Clock start karna
updateLiveClock();
