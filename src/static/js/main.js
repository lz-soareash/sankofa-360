/* ============================================================
   Sankofa 360 — comportamento
   Filtros da linha do tempo, índice ativo e progresso de leitura.
   Sem coleta de dados, sem armazenamento local.
   ============================================================ */

(function () {
  "use strict";

  /* ---------- Progresso de leitura ---------- */

  var progress = document.querySelector(".header-progress");

  if (progress) {
    var updateProgress = function () {
      var scrollable = document.documentElement.scrollHeight - window.innerHeight;
      var ratio = scrollable > 0 ? window.scrollY / scrollable : 0;
      progress.style.width = Math.min(100, Math.max(0, ratio * 100)) + "%";
    };

    updateProgress();
    window.addEventListener("scroll", updateProgress, { passive: true });
    window.addEventListener("resize", updateProgress);
  }

  /* ---------- Filtros da linha do tempo ---------- */

  var filterButtons = Array.prototype.slice.call(
    document.querySelectorAll(".filter-btn")
  );
  var timelineItems = Array.prototype.slice.call(
    document.querySelectorAll(".timeline__item")
  );
  var timelineStatus = document.querySelector(".timeline-status");

  if (filterButtons.length && timelineItems.length) {
    filterButtons.forEach(function (button) {
      button.addEventListener("click", function () {
        var filter = button.getAttribute("data-filter");

        filterButtons.forEach(function (other) {
          other.setAttribute("aria-pressed", String(other === button));
        });

        var visible = 0;
        timelineItems.forEach(function (item) {
          var show = filter === "all" || item.getAttribute("data-period") === filter;
          item.classList.toggle("is-hidden", !show);
          if (show) {
            visible += 1;
          }
        });

        if (timelineStatus) {
          timelineStatus.textContent =
            "Mostrando " + visible + " de " + timelineItems.length + " marcos.";
        }
      });
    });
  }

  /* ---------- Abrir marco indicado pela URL ---------- */

  if (window.location.hash) {
    var id = window.location.hash.slice(1);

    try {
      id = decodeURIComponent(id);
    } catch (error) {
      /* mantém o valor original */
    }

    var target = document.getElementById(id);

    if (target && target.tagName === "DETAILS") {
      target.open = true;
      target.scrollIntoView({ block: "start" });
    }
  }

  /* ---------- Índice da jornada ativo ---------- */

  var tocLinks = Array.prototype.slice.call(
    document.querySelectorAll('.toc a[href^="#"]')
  );

  if (tocLinks.length && "IntersectionObserver" in window) {
    var linkById = {};

    tocLinks.forEach(function (link) {
      var sectionId = link.getAttribute("href").slice(1);
      var section = document.getElementById(sectionId);
      if (section) {
        linkById[sectionId] = link;
      }
    });

    var setActive = function (sectionId) {
      tocLinks.forEach(function (link) {
        link.classList.remove("is-active");
      });
      if (linkById[sectionId]) {
        linkById[sectionId].classList.add("is-active");
      }
    };

    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            setActive(entry.target.id);
          }
        });
      },
      { rootMargin: "-18% 0px -70% 0px", threshold: 0 }
    );

    Object.keys(linkById).forEach(function (sectionId) {
      observer.observe(document.getElementById(sectionId));
    });
  }
})();
