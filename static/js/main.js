console.log("Premium SnehWatchCollection Loaded.");

// AUTOMATIC WATCH - SMOOTH SWEEPING FUNCTIONALITY FOR FLOATING CLOCK
function updateLiveClock() {
    const now = new Date();
    const ms = now.getMilliseconds();
    const seconds = now.getSeconds();
    const mins = now.getMinutes();
    const hours = now.getHours();

    const secondsDegrees = (((seconds + (ms / 1000)) / 60) * 360) + 90;
    const minsDegrees = (((mins + (seconds / 60)) / 60) * 360) + 90;
    const hoursDegrees = (((hours % 12 + (mins / 60)) / 12) * 360) + 90;

    const floatSecHand = document.getElementById('floatSecHand');
    const floatMinHand = document.getElementById('floatMinHand');
    const floatHourHand = document.getElementById('floatHourHand');
    
    if (floatSecHand && floatMinHand && floatHourHand) {
        floatSecHand.style.transform = `translateY(-50%) rotate(${secondsDegrees}deg)`;
        floatMinHand.style.transform = `translateY(-50%) rotate(${minsDegrees}deg)`;
        floatHourHand.style.transform = `translateY(-50%) rotate(${hoursDegrees}deg)`;
    }

    requestAnimationFrame(updateLiveClock);
}

// Start clock
updateLiveClock();