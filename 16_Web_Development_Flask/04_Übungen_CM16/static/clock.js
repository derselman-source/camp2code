function updateTime(){
    var currentTime = new Date()
    document.getElementById('dateAndTime').innerHTML = currentTime;
}
setInterval(updateTime, 1000);