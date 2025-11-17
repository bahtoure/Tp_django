// Exemple simple : alerte quand on sauvegarde un élève
document.addEventListener('DOMContentLoaded', function() {
    const saveButtons = document.querySelectorAll('.submit-row input[name="_save"]');
    
    saveButtons.forEach(button => {
        button.addEventListener('click', function(event) {
            alert("Vous allez enregistrer cet élève !");
        });
    });
});
