function addMovie() {
    var movieTitle = document.getElementById("inputTitle").value;
    var movieYear = document.getElementById("inputYear").value;
    var movieActors = document.getElementById("inputActor").value;

    if (movieTitle && movieYear && movieActors) {
        const movieList = document.getElementById("movieList");
        const listItem = document.createElement("li");
        const checkbox = document.createElement("input");
        checkbox.type = "checkbox";

        const movieDetails = document.createTextNode(" " + movieTitle + " (" + movieYear + ") - " + movieActors);
        listItem.appendChild(checkbox);
        listItem.appendChild(movieDetails);
        movieList.appendChild(listItem);
    }
    document.getElementById("inputTitle").value = "";
    document.getElementById("inputYear").value = "";
    document.getElementById("inputActor").value = "";
}

function removeSelectedChildren() {
    var checkedBoxes = document.querySelectorAll("input[type='checkbox']:checked");
    for (var i = checkedBoxes.length - 1; i >= 0; i--) {
        checkedBoxes[i].parentNode.remove();
    }
}