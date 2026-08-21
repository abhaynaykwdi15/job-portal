// Basic client-side helpers
document.addEventListener('click', function(e){
  if (e.target.matches('[data-confirm]')){
    if (!confirm(e.target.dataset.confirm)) e.preventDefault();
  }
});
