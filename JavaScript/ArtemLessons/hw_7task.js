function pad2(n){
  return String(n).padStart(2,"0");
}
function formatHHMM(date){
  return `${pad2(date.getHours())}:${pad2(date.getMinutes())}`;
}

function scheduleAlarm(timeStr){
  const[hStr, mStr] = timeStr.split(":");
  const h = Number(hStr);
  const m = Number(mStr);

  if(
    Number.isNaN(h) || Number.isNaN(m) ||
    h < 0 || h > 23 || m < 0 || m > 59
  ){
    console.log("Incorrect format time! Use HH:MM instead.");
    return;
  }

  const now = new Date();

  const target = new Date(now);
  target.setHours(h, m, 0, 0);
  if(target.getTime() <= now.getTime()) {
    target.setDate(target.getDate() + 1);
  }

  const diffMs = target.getTime() - now.getTime();

  const totalMinutes = Math.floor(diffMs / 60000);
  const hoursLeft = Math.floor(totalMinutes / 60);
  const minsLeft = totalMinutes % 60;

  console.log(`Alarm in ${hoursLeft} hours and ${minsLeft} minutes (on ${formatHHMM(target)})`);

  setTimeout(()=>{
    const ringTime = new Date();
    console.log(`Ring Time! Now ${formatHHMM(ringTime)}`);
  }, diffMs)
}

scheduleAlarm("21:55")