gsap.registerPlugin(ScrollTrigger);

const lenis = new Lenis({ duration: 1.2, easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)) });
function raf(time) { lenis.raf(time); requestAnimationFrame(raf); }
requestAnimationFrame(raf);

// Terminal typing effect logic
const t1 = document.querySelector('.type-1');
const t2 = document.querySelector('.type-2');

gsap.to(t1, { opacity: 1, duration: 0.1, delay: 0.5 });
gsap.to(t2, { opacity: 1, duration: 0.1, delay: 1.2 });

// Text Scramble Effect (Hacker Decrypt Idea)
class TextScramble {
    constructor(el) {
        this.el = el;
        this.chars = '!<>-_\\\\/[]{}—=+*^?#________';
        this.update = this.update.bind(this);
    }
    setText(newText) {
        const oldText = this.el.innerText;
        const length = Math.max(oldText.length, newText.length);
        const promise = new Promise((resolve) => this.resolve = resolve);
        this.queue = [];
        for (let i = 0; i < length; i++) {
            const from = oldText[i] || '';
            const to = newText[i] || '';
            const start = Math.floor(Math.random() * 40);
            const end = start + Math.floor(Math.random() * 40);
            this.queue.push({ from, to, start, end });
        }
        cancelAnimationFrame(this.frameRequest);
        this.frame = 0;
        this.update();
        return promise;
    }
    update() {
        let output = '';
        let complete = 0;
        for (let i = 0, n = this.queue.length; i < n; i++) {
            let { from, to, start, end, char } = this.queue[i];
            if (this.frame >= end) {
                complete++;
                output += to;
            } else if (this.frame >= start) {
                if (!char || Math.random() < 0.28) {
                    char = this.randomChar();
                    this.queue[i].char = char;
                }
                output += `<span class="dull">${char}</span>`;
            } else {
                output += from;
            }
        }
        this.el.innerHTML = output;
        if (complete === this.queue.length) {
            this.resolve();
        } else {
            this.frameRequest = requestAnimationFrame(this.update);
            this.frame++;
        }
    }
    randomChar() {
        return this.chars[Math.floor(Math.random() * this.chars.length)];
    }
}

// Apply scramble hero text
setTimeout(() => {
    const heroTitle = document.querySelector('.scramble-hero');
    const fx = new TextScramble(heroTitle);
    fx.setText(heroTitle.getAttribute('data-target'));
}, 1800);

// Hover scramble on links and headings
document.querySelectorAll('.scramble').forEach(el => {
    const fx = new TextScramble(el);
    el.addEventListener('mouseenter', () => {
        fx.setText(el.getAttribute('data-target'));
    });
});

// Fade ups
gsap.utils.toArray('.fade-up').forEach((el) => {
    let delay = 0;
    if (el.classList.contains('delay-long')) delay = 3;
    if (el.classList.contains('delay-1')) delay = 0.2;
    if (el.classList.contains('delay-2')) delay = 0.4;

    gsap.from(el, {
        scrollTrigger: {
            trigger: el,
            start: "top 85%"
        },
        y: 30,
        opacity: 0,
        duration: 0.8,
        delay: delay,
        ease: "power3.out"
    });
});
