console.log("tags.js loaded");

const tagInput = document.getElementById("tag-input");
const addTagButton = document.getElementById("add-tag");
const tagsContainer = document.getElementById("tags-container");
const hiddenTags = document.getElementById("hidden-tags");

const existingTagsElement = document.getElementById("existing-tags");
let existingTags = [];

if (existingTagsElement) {
    existingTags = JSON.parse(existingTagsElement.textContent);
}

let tags = [...existingTags];

renderTags();

addTagButton.addEventListener("click", function () {

    const tag = tagInput.value.trim();

    if (tag === "") {
        return;
    }

    if (tags.some(t => t.toLowerCase() === tag.toLowerCase())) {
        alert("Tag already added");
        return;
    }

    tags.push(tag);

    renderTags();

    tagInput.value = "";

});


function renderTags() {

    tagsContainer.innerHTML = "";
    hiddenTags.innerHTML = "";

    tags.forEach(function (tag, index) {

        const span = document.createElement("span");

        span.classList.add("tag");

        span.innerHTML =
            tag +
            ' <button type="button" onclick="removeTag(' +
            index +
            ')">×</button> ';

        tagsContainer.appendChild(span);


        const input = document.createElement("input");

        input.type = "hidden";
        input.name = "tags";
        input.value = tag;

        hiddenTags.appendChild(input);

    });

}


function removeTag(index) {

    tags.splice(index, 1);

    renderTags();

}