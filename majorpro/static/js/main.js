/* =================================
------------------------------------
	WebUni - Education Template
	Version: 2.0 - Modernized JS
------------------------------------ 
==================================== */

'use strict';

(function($) {

	/*------------------
		Preloder
	--------------------*/
	$(window).on('load', function() {
		$(".loader").fadeOut(300);
		$("#preloder").delay(400).fadeOut("slow");
		
		/*------------------
			Gallery item
		--------------------*/
		if($('.course-items-area').length > 0 ) {
			var containerEl = document.querySelector('.course-items-area');
			var mixer = mixitup(containerEl, {
				callbacks: {
					onMixEnd: function() {
						animateCourseItems();
					}
				}
			});
		}
		
		animateOnLoad();
	});

	function animateOnLoad() {
		const heroText = document.querySelector('.hero-text');
		if (heroText) {
			heroText.style.opacity = '1';
			heroText.style.transform = 'translateY(0)';
		}
	}

	/*------------------
		Scroll Effects
	--------------------*/
	$(window).on('scroll', function() {
		var scrollTop = $(window).scrollTop();
		
		// Header scroll effect
		if (scrollTop > 100) {
			$('.header-section').addClass('scrolled');
		} else {
			$('.header-section').removeClass('scrolled');
		}
		
		// Fade in elements on scroll
		$('.fade-in').each(function() {
			var elementTop = $(this).offset().top;
			var windowHeight = $(window).height();
			
			if (scrollTop + windowHeight - 100 > elementTop) {
				$(this).addClass('visible');
			}
		});
	});

	/*------------------
		Navigation
	--------------------*/
	$('.nav-switch').on('click', function(event) {
		$('.main-menu').toggleClass('active');
		event.preventDefault();
	});

	$('.main-menu a').on('click', function() {
		if ($('.main-menu').hasClass('active')) {
			$('.main-menu').removeClass('active');
		}
	});

	$(document).on('click', function(event) {
		if (!$(event.target).closest('.main-menu').length && !$(event.target).closest('.nav-switch').length) {
			$('.main-menu').removeClass('active');
		}
	});

	/*------------------
		Background Set
	--------------------*/
	$('.set-bg').each(function() {
		var bg = $(this).data('setbg');
		$(this).css('background-image', 'url(' + bg + ')');
	});

	/*------------------
		Realated courses
	--------------------*/
    $('.rc-slider').owlCarousel({
		autoplay: true,
		loop: true,
		nav: true,
		dots: false,
		margin: 30,
		navText: ['<i class="fa fa-angle-left"></i>', '<i class="fa fa-angle-right"></i>'],
		responsive: {
			0: {
				items: 1
			},
			576: {
				items: 2
			},
			990: {
				items: 3
			},
			1200: {
				items: 4
			}
		}
	});

    /*------------------
		Accordions
	--------------------*/
	$('.panel-link').on('click', function(e) {
		var $this = $(this);
		var parent = $this.closest('.panel');
		var content = parent.find('.panel-body');
		
		if ($this.hasClass('collapsed')) {
			$this.removeClass('collapsed').addClass('active');
			content.slideDown(300);
		} else {
			$this.removeClass('active').addClass('collapsed');
			content.slideUp(300);
		}
		
		e.preventDefault();
	});

	/*------------------
		Circle progress
	--------------------*/
	$('.circle-progress').each(function() {
		var cpvalue = $(this).data("cpvalue");
		var cpcolor = $(this).data("cpcolor");
		var cptitle = $(this).data("cptitle");
		var cpid = $(this).data("cpid");

		$(this).append('<div class="' + cpid + '"></div><div class="progress-info"><h2>' + cpvalue + '%</h2><p>' + cptitle + '</p></div>');

		if (cpvalue < 100) {
			$('.' + cpid).circleProgress({
				value: '0.' + cpvalue,
				size: 176,
				thickness: 9,
				fill: cpcolor,
				emptyFill: "rgba(0, 0, 0, 0)"
			});
		} else {
			$('.' + cpid).circleProgress({
				value: 1,
				size: 176,
				thickness: 9,
				fill: cpcolor,
				emptyFill: "rgba(0, 0, 0, 0)"
			});
		}
	});

	/*------------------
		Course Items Animation
	--------------------*/
	function animateCourseItems() {
		$('.course-item').each(function(index) {
			$(this).css({
				'opacity': '0',
				'transform': 'translateY(30px)'
			});
			
			setTimeout(() => {
				$(this).css({
					'opacity': '1',
					'transform': 'translateY(0)',
					'transition': 'all 0.5s ease-out'
				});
			}, index * 100);
		});
	}

	/*------------------
		Smooth Scroll
	--------------------*/
	$('a[href^="#"]').on('click', function(e) {
		var target = $(this.getAttribute('href'));
		if (target.length) {
			e.preventDefault();
			$('html, body').stop().animate({
				scrollTop: target.offset().top - 80
			}, 800);
		}
	});

	/*------------------
		Form Enhancements
	--------------------*/
	$('input, textarea').each(function() {
		var $this = $(this);
		$this.on('focus', function() {
			$(this).closest('.form-group, .signup-form, .contact-form, .course-search-form').addClass('focused');
		});
		$this.on('blur', function() {
			if (!$(this).val()) {
				$(this).closest('.form-group, .signup-form, .contact-form, .course-search-form').removeClass('focused');
			}
		});
	});

	/*------------------
		Hover Effects for Cards
	--------------------*/
	$('.categorie-item, .course-item').on('mouseenter', function() {
		$(this).addClass('hovering');
	}).on('mouseleave', function() {
		$(this).removeClass('hovering');
	});

	/*------------------
		Lazy Load Images
	--------------------*/
	if ('IntersectionObserver' in window) {
		const imageObserver = new IntersectionObserver((entries, observer) => {
			entries.forEach(entry => {
				if (entry.isIntersecting) {
					const image = entry.target;
					if (image.dataset.src) {
						image.src = image.dataset.src;
						image.removeAttribute('dataset.src');
					}
					imageObserver.unobserve(image);
				}
			});
		});

		document.querySelectorAll('img[data-src]').forEach(img => {
			imageObserver.observe(img);
		});
	}

})(jQuery);
