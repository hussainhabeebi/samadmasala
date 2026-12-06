/*
 * Spice story scroll animation (GSAP + ScrollTrigger).
 * Loaded on demand by index.html when the section is near the viewport.
 *
 * Scenes: whole spices fly in -> they are ground into a powder cloud ->
 * the powder flows into the jar -> label shine + "Shop now".
 *
 * Performance rules: only transform and opacity are animated; geometry is
 * measured once per refresh, never during scroll.
 */
(function () {
    window.initSpiceStory = function (section, opts) {
        var gsap = window.gsap, ScrollTrigger = window.ScrollTrigger;
        if (!gsap || !ScrollTrigger) return;
        gsap.registerPlugin(ScrollTrigger);
        // Mobile address bars resize the viewport while scrolling; don't recalculate for that.
        ScrollTrigger.config({ ignoreMobileResize: true });

        var track = (opts && opts.track) || function () {};
        var stage = section.querySelector('.story-stage');
        var spices = Array.prototype.slice.call(section.querySelectorAll('.story-spice'));
        var caps = section.querySelectorAll('.story-cap');
        var dustWrap = section.querySelector('.story-dust');
        var stream = section.querySelector('.story-stream');
        var jar = section.querySelector('.story-jar');
        var shine = section.querySelector('.story-shine span');
        var cta = section.querySelector('.story-cta');

        // Fewer particles on low-end phones.
        var lowEnd = (navigator.hardwareConcurrency || 4) <= 4 || (navigator.deviceMemory || 4) <= 2;
        var DOTS = lowEnd ? 12 : 22;
        var dots = [];
        for (var i = 0; i < DOTS; i++) {
            var d = document.createElement('i');
            var size = 6 + Math.random() * 9;
            d.style.width = d.style.height = size + 'px';
            d.style.marginLeft = d.style.marginTop = (-size / 2) + 'px';
            d._angle = Math.random() * Math.PI * 2;
            d._radius = 0.35 + Math.random() * 0.65;
            d._jitter = Math.random() * 2 - 1;
            dustWrap.appendChild(d);
            dots.push(d);
        }

        var rotations = spices.map(function (el) {
            return parseFloat(getComputedStyle(el).getPropertyValue('--r')) || 0;
        });

        // Geometry, measured on every ScrollTrigger refresh (resize, orientation change).
        var geo = {};
        function measure() {
            var W = stage.clientWidth, H = stage.clientHeight;
            geo.cx = W * 0.5;
            geo.cy = H * 0.42;
            geo.cloud = Math.min(W, H) * 0.22;
            geo.mouthY = jar.offsetTop + jar.offsetHeight * 0.14 - geo.cy;
            geo.jarW = jar.offsetWidth;
            geo.far = Math.max(W, H) * 0.75;
            geo.spices = spices.map(function (el) {
                var bx = el.offsetLeft + el.offsetWidth / 2;
                var by = el.offsetTop + el.offsetHeight / 2;
                var dx = bx - geo.cx, dy = by - geo.cy;
                var len = Math.max(1, Math.sqrt(dx * dx + dy * dy));
                return {
                    toCx: geo.cx - bx, toCy: geo.cy - by,
                    fromX: dx / len * geo.far, fromY: dy / len * geo.far
                };
            });
            gsap.set(stream, { top: geo.cy, height: Math.max(0, geo.mouthY) });
        }
        ScrollTrigger.addEventListener('refreshInit', measure);
        measure();

        section.classList.add('is-animated');
        gsap.set(spices, { rotation: function (i) { return rotations[i]; } });
        gsap.set([jar, cta], { xPercent: -50, x: 0 });

        var isDesktop = window.matchMedia('(min-width: 1024px)').matches;
        var completed = false;

        // Part 1 (not pinned): spices drift in while the section scrolls into view,
        // so the stage is never an empty box.
        gsap.timeline({
            defaults: { ease: 'power2.out' },
            scrollTrigger: {
                trigger: stage,
                start: 'top 95%',
                end: 'center center',
                scrub: 0.6,
                invalidateOnRefresh: true
            }
        })
          .from(spices, {
              x: function (i) { return geo.spices[i].fromX; },
              y: function (i) { return geo.spices[i].fromY; },
              rotation: function (i) { return rotations[i] - 120; },
              opacity: 0,
              duration: 1, stagger: 0.03
          }, 0)
          .fromTo(caps[0], { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.5 }, 0.4);

        // Part 2 (pinned): grinding, powder and bottling. Tweens that continue from
        // part 1 use immediateRender:false so they don't override its starting state.
        var tl = gsap.timeline({
            defaults: { ease: 'power2.out' },
            scrollTrigger: {
                trigger: stage,
                start: 'center center',
                end: function () { return '+=' + Math.round(window.innerHeight * (isDesktop ? 1.1 : 0.8)); },
                pin: stage,
                scrub: 0.6,
                anticipatePin: 1,
                invalidateOnRefresh: true,
                onUpdate: function (self) {
                    if (!completed && self.progress > 0.97) {
                        completed = true;
                        track('story_complete', {});
                    }
                }
            }
        });

        // Scene 2: spices swirl into the centre and become powder.
        tl.fromTo(caps[0], { opacity: 1, y: 0 }, { opacity: 0, y: -20, duration: 0.4, immediateRender: false }, 0)
          .fromTo(spices, {
              x: 0, y: 0, scale: 1, opacity: 1,
              rotation: function (i) { return rotations[i]; }
          }, {
              x: function (i) { return geo.spices[i].toCx; },
              y: function (i) { return geo.spices[i].toCy; },
              rotation: function (i) { return rotations[i] + 200; },
              scale: 0.15, opacity: 0,
              duration: 1, stagger: 0.02, ease: 'power2.in', immediateRender: false
          }, 0)
          .fromTo(caps[1], { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.4 }, 0.3)
          .fromTo(dots, { x: 0, y: 0, scale: 0, opacity: 0 }, {
              x: function (i) { return Math.cos(dots[i]._angle) * dots[i]._radius * geo.cloud; },
              y: function (i) { return Math.sin(dots[i]._angle) * dots[i]._radius * geo.cloud * 0.7; },
              scale: 1, opacity: 1, duration: 0.8, stagger: 0.01
          }, 0.7)

        // Scene 3: the jar rises and the powder flows in.
          .to(caps[1], { opacity: 0, y: -20, duration: 0.4 }, 1.6)
          .fromTo(jar, { y: 90, opacity: 0 }, { y: 0, opacity: 1, duration: 0.8 }, 1.5)
          .fromTo(caps[2], { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.4 }, 1.8)
          .fromTo(stream, { scaleY: 0, opacity: 1 }, { scaleY: 1, duration: 0.5, ease: 'none' }, 2.0)
          .to(dots, {
              x: function (i) { return dots[i]._jitter * geo.jarW * 0.1; },
              y: function () { return geo.mouthY; },
              scale: 0.4, opacity: 0, duration: 0.8, stagger: 0.015, ease: 'power2.in'
          }, 2.0)
          .to(stream, { opacity: 0, duration: 0.3 }, 2.8)

        // Finish: label shine and call to action.
          .fromTo(shine, { xPercent: -150 }, { xPercent: 320, duration: 0.6, ease: 'none' }, 2.9)
          .fromTo(cta, { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.4 }, 3.0);

        // Fonts and late images can shift the page; recalculate once everything has loaded.
        if (document.readyState === 'complete') ScrollTrigger.refresh();
        else window.addEventListener('load', function () { ScrollTrigger.refresh(); });
    };
})();
