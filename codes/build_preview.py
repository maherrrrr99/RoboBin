"""Generate the self-contained display simulation from the kiosk page."""
from pathlib import Path

base = Path(__file__).resolve().parent
page = (base / "RoboBin_Screen/RoboBin_Display.html").read_text(encoding="utf-8")
start = page.index(" $('requestStop').addEventListener")
sound = page.index(" $('soundToggle').addEventListener", start)
end = page.index(" let ready=false", sound)
page = page[:start] + page[sound:end] + """
 const sequence = ['stopped','moving','keep-clear'];
 let index = 0, timer;
 function show(i) {
   clearTimeout(timer);
   index = i;
   setState(sequence[i]);
   $('modeText').textContent='Simulation · محاكاة';
   timer = setTimeout(() => show((index+1)%3), 6500);
 }
 $('requestStop').addEventListener('click', () => show(0));
 window.addEventListener('keydown', event => {
   if (event.key === 'ArrowRight') show((index+1)%3);
   if (event.key === 'ArrowLeft') show((index+2)%3);
 });
 window.addEventListener('pagehide',stopWarningAudio);
 document.querySelector('.progress').hidden=true;
 show(0);
 updateSoundControl();
})();
</script></body></html>
"""
assert "fetch(" not in page
(base / "Display-Preview.html").write_bytes(page.encode("utf-8"))
