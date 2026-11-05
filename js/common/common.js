(function ($) {
    /* ページ内リンクの処理  */
    $(function () {
        // #で始まるアンカーをクリックした場合に処理
        var headerHeight = $('#header').innerHeight();
        $('a.pagelink[href^=#]').click(function () {

            // スクロールの速度
            var speed = 400; // ミリ秒
            // アンカーの値取得
            var href = $(this).attr("href");
            // 移動先を取得
            var target = $(href == "#" || href == "" ? 'html' : href);
            // 移動先を数値で取得
            var position = target.offset().top - headerHeight;
            // スムーススクロール
            $('body,html').animate({ scrollTop: position }, speed, 'swing');
            return false;
        });

        $(window).on('load', function () {
            var urlHash = location.hash;
            if (urlHash) {
                setTimeout(function () {
                    var target = $(urlHash);
                    var position = target.offset().top - headerHeight;
                    $('body,html').stop().animate({ scrollTop: position }, 500);
                }, 100);
                return false;
            }
        });

    });

    /* .imghover ホバーした時の処理  */
    $(function () {
        $('.imghover').live('mouseenter', function () {
            $(this).not(':animated').animate({ 'opacity': '0.7' }, { duration: 200 });
        });
        $('.imghover').live('mouseleave', function () {
            $(this).animate({ 'opacity': '1' }, { duration: 200 });
        });
    });

    /* .imgchange ホバーした時の処理（画像変更）  */
    //画像に直接付ける場合

    $(function () {
        $('.imgchange').mouseenter(function () {
            if (!$(this).hasClass('active')) {
                $(this).attr('src', $(this).attr('src').replace('.jpg', '_on.jpg'));
                $(this).attr('src', $(this).attr('src').replace('.gif', '_on.gif'));
                $(this).attr('src', $(this).attr('src').replace('.png', '_on.png'));
            };
        });
        $('.imgchange').mouseleave(function () {
            if (!$(this).hasClass('active')) {
                $(this).attr('src', $(this).attr('src').replace('_on.jpg', '.jpg'));
                $(this).attr('src', $(this).attr('src').replace('_on.gif', '.gif'));
                $(this).attr('src', $(this).attr('src').replace('_on.png', '.png'));
            };
        });
    });

    /*      グローバルナビのカレント      */
    $(function () {
        $(document).ready(function () {
            if (document.URL.match(/..irinfo/)) {
                $('.l-gNav-05').addClass('is-navactive');
            } else if (document.URL.match(/..company/)) {
                $('.l-gNav-06').addClass('is-navactive');
            } else if (document.URL.match(/..seminar/)) {
                $('.l-gNav-03').addClass('is-navactive');
            } else if (document.URL.match(/..solution/)) {
                $('.l-gNav-02').addClass('is-navactive');
            } else if (document.URL.match(/..sitemap/) || document.URL.match(/..policy/) || document.URL.match(/..news/)) {
            } else if (document.URL.match(/../)) {
                $('.l-gNav-01').addClass('is-navactive');
            }
        });
    });

    /*       メガナビのホバー       */
    $(function () {
        $('.l-gNav-04,.l-gNav-05,.l-gNav-06').mouseenter(function () {
            $(this).find('.meganav').stop().fadeIn(200);
            $(".is-overlay").stop().fadeIn(200);
        });
        $('.l-gNav-01,.l-gNav-02,.l-gNav-03,.l-gNav-04,.l-gNav-05,.l-gNav-06').mouseleave(function () {
            $(this).find('.meganav').stop().fadeOut(200);
            $(".is-overlay").stop().fadeOut(200);
        });
    });

    /*         RSS         */
    $(function () {
        $('.is-rss').click(function () {
            $('.RSS').fadeIn(300);
            $(".is-overlay2").fadeIn(300);
        });
        $('.is-rss-close,.is-overlay2').click(function () {
            $('.RSS').fadeOut(300);
            $(".is-overlay2").fadeOut(300);
        });
    });

    /* ハンバーガーナビ開閉 */
    $(function () {
        $(".l-gNav-sp-open,.l-gNav-sp-close").on("click", function () {
            if ($(".l-gNav-sp-inner").hasClass("is-open")) {
                $(".l-gNav-sp-bg").fadeOut();
            } else {
                $(".l-gNav-sp-bg").fadeIn();
            }
            $(".l-gNav-sp-inner").toggleClass("is-open");
        });
    });

    /* 会社情報関連ページ：SPスライダー */
    $(function () {
        $(window).on('load resize', function () {
            var width = $(window).width();
            if ($('.p-relation')[0]) {
                if (width <= 768) {
                    $('.p-relation').not('.slick-initialized').slick({
                        slidesToShow: 3,
                        autoplay: true,
                        autoplaySpeed: 4000,
                        dots: false,
                        centerPadding: "10px",
                    });
                }
                else {
                    $('.p-relation.slick-initialized').slick('unslick');
                }
            }
        });
    })


    /* 汎用アコーディオンメニュー */
    /*
        .f-open-btn：開閉ボタン
        .f-open-tgt：開閉するコンテンツ
        .f-open-btnに.is-openをつけると初期状態がオープンになる
     */
    $(function () {

        function acordionSetting() {
            var width = $(window).width();
            if (width <= 768) {
                $(".f-open-btn").each(function () {
                    if (!$(this).hasClass("is-open")) {
                        $(this).next(".f-open-tgt").hide();
                    };
                });
            } else {
                $(".f-open-tgt").show();
            }
        };

        if ($(".f-open-btn").length) {
            acordionSetting();
            $(window).resize(function () {
                acordionSetting();
            });
        }

        $(".f-open-btn").on("click", function () {
            $(this).next(".f-open-tgt").slideToggle();
            $(this).toggleClass("is-open");
        });
    })



    /* animation
    ------------------------------*/

    $(function () {
        // scroll effects
        $.fn.acs = function (options) {

            var elements = this;
            var defaults = {
                screenPos: 0.8,
                className: 'is-animated'
            };
            var setting = $.extend(defaults, options);


            $(window).on('load scroll', function () {
                add_class_in_scrolling();
            });

            function add_class_in_scrolling() {
                var winScroll = $(window).scrollTop();
                var winHeight = $(window).height();
                var scrollPos = winScroll + (winHeight * setting.screenPos);

                if (elements.offset().top < scrollPos) {
                    elements.addClass(setting.className);
                }
            }
        }

        $('.anm, [class*="anm-"], .anm-list > *').each(function () {
            $(this).acs();
        });

        // list animation delay
        $.fn.anmDelay = function (options) {
            var elements = this;
            var defaults = {
                delay: 0.2,
                property: 'animation-delay'
            };
            var setting = $.extend(defaults, options);

            var index = elements.index();
            var time = index * setting.delay;
            elements.css(setting.property, time + 's');
        }

        $('.anm-list > *').each(function () {
            $(this).anmDelay();
        });
    })


    /* PCメニュー開閉
    ------------------------------*/

    $(function () {
        function navConstructor($nav) {
            var _this = this;
            var attr = $nav.attr('data-child');
            this.nav = $nav;
            this.navChild = $('#header .sub-menu-list').filter('.' + attr);
            this.flag = false;
            this.timer = null;

            var deviceFlag = 0; // 0 : PC ,  1 : SP
            deviceFlag = $('body').css('position') === 'relative' ? 1 : 0;

            this.nav.find('> .category').on({
                'mouseenter': function (e) {
                    if (deviceFlag) return;
                    _this.flag = true;
                    _this.clearTimer();
                    _this.mouseEnter();
                },
                'mouseleave': function (e) {
                    _this.flag = false;
                    _this.mouseLeave();
                }
            });
            this.navChild.on({
                'mouseenter': function (e) {
                    if (deviceFlag) return;
                    _this.flag = true;
                    _this.clearTimer();
                },
                'mouseleave': function (e) {
                    _this.flag = false;
                    _this.mouseLeave();
                }
            });
        }
        navConstructor.prototype.clearTimer = function () {
            if (this.timer) {
                clearTimeout(this.timer);
            }
        }
        navConstructor.prototype.mouseEnter = function () {
            this.nav.addClass('is-selected');
            this.navChild.addClass('is-selected');
            this.clearTimer();
        }
        navConstructor.prototype.mouseLeave = function () {
            var _this = this;

            // timerが存在する場合は初期化して再構成
            this.clearTimer();

            this.timer = setTimeout(function () {
                _this.timer = null;
                if (!this.flag) {
                    _this.closeNavChild();
                }
            }, 100);
        }
        navConstructor.prototype.closeNavChild = function () {
            this.nav.removeClass('is-selected');
            this.navChild.removeClass('is-selected');
        }
        // コンストラクターを生成
        $('#header .nav-area .has-child').each(function () {
            new navConstructor($(this));
        });
    });


    /* sp menu
    ------------------------------*/
    $(function () {
        $('body').prepend('<div id="menu-bg"></div>');

        var scroll = 0;
        var stopScroll = function () {
            scroll = $(window).scrollTop();
            $('html').addClass('is-fixed').css('top', -scroll);
        };
        var stopScrollOff = function () {
            $('html').removeClass('is-fixed').removeAttr('style');
            $(window).scrollTop(scroll);
        };

        var menu = $('.nav-area'),
            menuBtn = $('.btn-menu'),
            menuBg = $('#menu-bg');

        var menuOpen = function () {
            menuBtn.addClass('is-open');
            menuBg.addClass('is-open');
            menu.addClass('is-open');
        };
        var menuClose = function () {
            menuBtn.removeClass('is-open');
            menuBg.removeClass('is-open');
            menu.removeClass('is-open');
        };

        menuBtn.on('click', function () {
            if ($(this).hasClass('is-open')) {
                menuClose();
                stopScrollOff();
            } else {
                menuOpen();
                stopScroll();
            }
        });

        $('.has-child a').on('click', function () {
            menuClose();
            stopScrollOff();
        });

        menuBg.on('click', function () {
            menuClose();
            stopScrollOff();
        });
    });

    /* SP子メニュー
    ------------------------------*/
    $(function () {
        $('.nav-area .category').click(function () {
            $(this).next('ul').stop().slideToggle();
            $(this).toggleClass('is-active');
        });
    })

    /* header 横スクロール
    ------------------------------*/
    $(window).on("scroll", function () {
        $("#header").css("left", -$(window).scrollLeft());
    });

    /* search
    ------------------------------*/
    $(function () {
        $('.search-switch').click(function () {
            $(this).toggleClass('is-active');
            $(this).next($('.search')).toggleClass('is-active');
        });
    })


    /* column
    ------------------------------*/

    $(function () {
        $(window).on('load resize', function () {
            var width = $(window).width();
            if ($('.p-column-list')[0]) {
                if (width <= 768) {
                    $('.p-column-list').not('.slick-initialized').slick({
                        slidesToShow: 1,
                        autoplay: true,
                        autoplaySpeed: 4000,
                        dots: false,
                    });
                }
                else {
                    $('.p-column-list.slick-initialized').slick('unslick');
                }
            }
        });
    })

    $(function () {
        if ($('.p-column-list')[0]) {
            $('.p-column-list .ttl').matchHeight();
        }
    })
})(jQuery);