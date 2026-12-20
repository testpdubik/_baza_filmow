function addMovie() {
    var movieTitle = document.getElementById("inputTitle").value;
    var movieYear = document.getElementById("inputYear").value;
    var movieActors = document.getElementById("inputActor").value;

    if (movieTitle && movieYear && movieActors) {
        const movieList = document.getElementById("movieList");
        const listItem = document.createElement("li");
        listItem.innerHTML = "<input type='checkbox'> " + movieTitle + " (" + movieYear + ") - " + movieActors;
        movieList.appendChild(listItem);
    }
    document.getElementById("inputTitle").value = "";
    document.getElementById("inputYear").value = "";
    document.getElementById("inputActor").value = "";
}

function removeSelectedChildren() {
    var checkedBoxes = document.querySelectorAll("input[type='checkbox']:checked");
    console.log(checkedBoxes)
    for (var i = 0; i < checkedBoxes.length; i++) {
        document.getElementById("movieList").removeChild(checkedBoxes[i].parentNode);
        console.log(checkedBoxes[i])
    }
}