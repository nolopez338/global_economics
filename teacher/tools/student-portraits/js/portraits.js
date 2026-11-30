"use strict";

/* =========================================================
   State
   ========================================================= */

const state = {
    pngFiles: [],
    imageUrls: [],
    selectedGroups: new Set(),
    practiceStudents: [],
    practiceMistakes: [],
    practiceMistakeCount: 0,
    practiceTotalStudents: 0,
    practiceRound: 1,
    practiceIndex: 0,
    practiceActive: false
};

/* =========================================================
   DOM
   ========================================================= */

const selectFolderBtn = document.getElementById("selectFolderBtn");
const folderInput = document.getElementById("folderInput");
const searchInput = document.getElementById("searchInput");
const sortSelect = document.getElementById("sortSelect");
const practiceModeBtn = document.getElementById("practiceModeBtn");

const cardsContainer = document.getElementById("cards");

const studentCount = document.getElementById("studentCount");
const statusGroupCounts = Object.fromEntries(
    ["A", "B", "C", "D", "E"].map(group => [
        group,
        document.getElementById(`statusGroup${group}`)
    ])
);
const statusNoGroup = document.getElementById("statusNoGroup");

const folderInfo = document.getElementById("folderInfo");
const statusMessage = document.getElementById("statusMessage");

const groupCards = document.querySelectorAll(".group-card");

const practiceView = document.getElementById("practiceView");
const practiceProgress = document.getElementById("practiceProgress");
const practiceScore = document.getElementById("practiceScore");
const practicePicture = document.getElementById("practicePicture");
const practiceInput = document.getElementById("practiceInput");
const practiceSubmitBtn = document.getElementById("practiceSubmitBtn");
const practiceResult = document.getElementById("practiceResult");
const practiceResultMessage = document.getElementById("practiceResultMessage");
const practiceFullName = document.getElementById("practiceFullName");
const practiceNextBtn = document.getElementById("practiceNextBtn");

/* =========================================================
   Group filtering
   ========================================================= */

function getStudentGroup(filename) {
    return PortraitFilenames.group(filename);
}

function updateGroupCardStates() {
    groupCards.forEach(card => {
        const group = card.dataset.group;
        const checkbox = card.querySelector("input");

        const selected = state.selectedGroups.has(group);

        checkbox.checked = selected;
        card.classList.toggle("selected", selected);
    });
}

groupCards.forEach(card => {
    card.querySelector("input").addEventListener("change", () => {

        const group = card.dataset.group;

        if (state.selectedGroups.has(group)) {
            state.selectedGroups.delete(group);
        } else {
            state.selectedGroups.add(group);
        }

        updateGroupCardStates();
        renderStudents();

        if (state.practiceActive) {
            exitPracticeMode();
        }
    });
});

/* =========================================================
   Utility functions
   ========================================================= */

function showStatus(message, type = "info") {
    statusMessage.textContent = message;
    statusMessage.className = `status-message visible ${type}`;
}

function humanizeFilename(filename) {
    return filename
        .replace(/\.png$/i, "")
        .replace(/_/g, " ")
        .trim()
        .replace(/\s+/g, " ")
        .replace(/\b\w/g, char => char.toUpperCase());
}

/* =========================================================
   Local folder selection - Read Only
   ========================================================= */

function selectPicturesFolder() {
    // Clearing the value ensures selecting the same folder fires "change".
    folderInput.value = "";
    folderInput.click();
}

function loadPicturesFolder(fileList) {
    if (!fileList.length) {
        return;
    }

    try {
        document.body.classList.add("loading");

        scanPngFiles(fileList);
        updateStatusCounters();
        renderStudents();

        const firstRelativePath = fileList[0].webkitRelativePath;
        const folderName = firstRelativePath
            ? firstRelativePath.split("/")[0]
            : "Selected folder";

        folderInfo.textContent =
            `Project folder: ${folderName}`;

        searchInput.disabled = false;
        sortSelect.disabled = false;
        practiceModeBtn.disabled = false;

        showStatus(
            state.pngFiles.length > 0
                ? "Pictures folder loaded successfully."
                : "The selected folder does not contain any PNG files.",
            state.pngFiles.length > 0 ? "success" : "warning"
        );

    } catch (error) {
        console.error(error);

        showStatus(
            `Could not load the pictures folder: ${error.message}`,
            "error"
        );
    } finally {
        document.body.classList.remove("loading");
    }
}

function scanPngFiles(fileList) {
    state.pngFiles = Array.from(fileList)
        .filter(file => /\.png$/i.test(file.name))
        .map(file => ({
            name: file.name,
            relativePath: file.webkitRelativePath || file.name,
            file
        }));

    state.pngFiles.sort((a, b) =>
        a.name.localeCompare(
            b.name,
            undefined,
            {
                sensitivity: "base"
            }
        )
    );
}

function updateStatusCounters() {
    const counts = { A: 0, B: 0, C: 0, D: 0, E: 0 };
    let noGroupCount = 0;

    state.pngFiles.forEach(file => {
        const group = getStudentGroup(file.name);

        if (group) {
            counts[group]++;
        } else {
            noGroupCount++;
        }
    });

    studentCount.textContent = state.pngFiles.length;
    statusNoGroup.textContent = noGroupCount;

    groupCards.forEach(card => {
        const group = card.dataset.group;
        statusGroupCounts[group].textContent = counts[group];
        card.querySelector(".group-card-label").textContent =
            `${group} (${counts[group]})`;
    });
}

/* =========================================================
   Filtering
   ========================================================= */

function getFilteredStudents() {
    const searchTerm =
        searchInput.value.trim().toLowerCase();

    const sortDirection =
        sortSelect.value;

    const files = [...state.pngFiles];

    files.sort((a, b) => {
        const comparison =
            humanizeFilename(a.name)
                .localeCompare(
                    humanizeFilename(b.name),
                    undefined,
                    {
                        sensitivity: "base"
                    }
                );

        return sortDirection === "az"
            ? comparison
            : -comparison;
    });

    return files.filter(file => {
        const group =
            getStudentGroup(file.name);

        if (
            state.selectedGroups.size > 0 &&
            !state.selectedGroups.has(group)
        ) {
            return false;
        }

        if (!searchTerm) {
            return true;
        }

        return (
            file.name
                .toLowerCase()
                .includes(searchTerm) ||
            humanizeFilename(file.name)
                .toLowerCase()
                .includes(searchTerm)
        );
    });
}

/* =========================================================
   Rendering
   ========================================================= */

function renderStudents() {
    state.imageUrls.forEach(url =>
        URL.revokeObjectURL(url)
    );

    state.imageUrls = [];

    const filtered = getFilteredStudents();

    cardsContainer.innerHTML = "";

    if (!filtered.length) {
        cardsContainer.innerHTML = `
            <div class="empty">
                No matching PNG files found.
            </div>
        `;

        return;
    }

    for (const file of filtered) {
        const card =
            document.createElement("article");

        card.className = "card";

        const pictureContainer =
            document.createElement("div");

        pictureContainer.className =
            "picture-container";

        const img =
            document.createElement("img");

        img.alt =
            humanizeFilename(file.name);

        img.loading = "lazy";

        const content =
            document.createElement("div");

        content.className = "card-content";

        const studentName =
            document.createElement("div");

        studentName.className =
            "student-name";

        studentName.textContent =
            humanizeFilename(file.name);

        const currentFilename =
            document.createElement("div");

        currentFilename.className =
            "current-filename";

        currentFilename.textContent =
            `Current: ${file.relativePath}`;

        content.appendChild(studentName);
        content.appendChild(currentFilename);

        card.appendChild(pictureContainer);
        card.appendChild(content);

        cardsContainer.appendChild(card);

        createImagePreview(
            file.file,
            img,
            pictureContainer
        );
    }
}

function createImagePreview(
    file,
    img,
    container
) {
    try {
        const url =
            URL.createObjectURL(file);

        state.imageUrls.push(url);

        img.src = url;

        container.appendChild(img);

    } catch (error) {
        const placeholder =
            document.createElement("div");

        placeholder.className =
            "picture-placeholder";

        placeholder.textContent =
            "Could not load image.";

        container.appendChild(placeholder);
    }
}

/* =========================================================
   Practice Mode
   ========================================================= */

function getPracticeFullNameFromFilename(filename) {
    return StudentNameMatcher.getFullName(filename);
}

function shuffleStudents(students) {
    const shuffled = [...students];

    for (let index = shuffled.length - 1; index > 0; index--) {
        const randomIndex = Math.floor(
            Math.random() * (index + 1)
        );

        [shuffled[index], shuffled[randomIndex]] =
            [shuffled[randomIndex], shuffled[index]];
    }

    return shuffled;
}

function showPracticeFullName(fullName, matchedIndexes) {
    const components =
        StudentNameMatcher.getNameComponents(fullName);
    const matched = new Set(matchedIndexes);
    let position = 0;

    practiceFullName.replaceChildren();

    components.forEach((component, index) => {
        practiceFullName.append(
            fullName.slice(position, component.start)
        );

        if (matched.has(index)) {
            const strong = document.createElement("strong");
            strong.textContent = component.text;
            practiceFullName.appendChild(strong);
        } else {
            practiceFullName.append(component.text);
        }

        position = component.end;
    });

    practiceFullName.append(fullName.slice(position));
}

function enterPracticeMode() {
    const filtered = getFilteredStudents();

    if (!filtered.length) {
        showStatus(
            "There are no students matching the current search and group filters.",
            "warning"
        );
        return;
    }

    state.practiceStudents = shuffleStudents(filtered);
    state.practiceMistakes = [];
    state.practiceMistakeCount = 0;
    state.practiceTotalStudents = filtered.length;
    state.practiceRound = 1;
    state.practiceIndex = 0;
    state.practiceActive = true;

    cardsContainer.style.display = "none";
    practiceView.classList.add("visible");

    renderPracticeStudent();
}

function renderPracticeStudent() {
    if (
        !state.practiceActive ||
        !state.practiceStudents.length
    ) {
        return;
    }

    const student =
        state.practiceStudents[state.practiceIndex];

    const roundLabel = state.practiceRound === 1
        ? "Round 1"
        : `Mistake Round ${state.practiceRound - 1}`;

    practiceProgress.textContent =
        `${roundLabel} · Student ${state.practiceIndex + 1} of ${state.practiceStudents.length}`;
    updatePracticeScore();

    practicePicture.innerHTML = "";

    const img =
        document.createElement("img");

    img.alt = "Student portrait";

    practicePicture.appendChild(img);

    loadPracticeImage(student.file, img);

    practiceInput.value = "";
    practiceInput.disabled = false;
    practiceSubmitBtn.disabled = false;

    practiceResult.className =
        "practice-result";

    practiceResultMessage.textContent = "";
    practiceFullName.textContent = "";

    practiceNextBtn.classList.remove("visible");

    practiceInput.focus();
}

function loadPracticeImage(file, img) {
    try {
        const url =
            URL.createObjectURL(file);

        state.imageUrls.push(url);

        img.src = url;

    } catch (error) {
        if (!img.isConnected) {
            return;
        }

        practicePicture.innerHTML = "";

        const placeholder =
            document.createElement("div");

        placeholder.className =
            "picture-placeholder";

        placeholder.textContent =
            "Could not load image.";

        practicePicture.appendChild(placeholder);
    }
}

function updatePracticeScore() {
    practiceScore.textContent =
        `Mistakes ${state.practiceMistakeCount} / Total Students ${state.practiceTotalStudents}`;
}

function submitPracticeAnswer() {
    if (
        !state.practiceActive ||
        !state.practiceStudents.length
    ) {
        return;
    }

    const student =
        state.practiceStudents[state.practiceIndex];

    if (!student) {
        return;
    }

    const fullName =
        getPracticeFullNameFromFilename(student.name);

    const answerMatch = StudentNameMatcher.matchAnswer(
        practiceInput.value,
        student.name
    );
    const correct = answerMatch.correct;

    practiceInput.disabled = true;
    practiceSubmitBtn.disabled = true;

    practiceResult.classList.add("visible");

    showPracticeFullName(
        fullName,
        answerMatch.matchedComponentIndexes
    );

    if (correct) {
        practiceResult.classList.remove("error");
        practiceResult.classList.add("correct");

        practiceResultMessage.textContent =
            "Correct!";
    } else {
        state.practiceMistakes.push(student);
        state.practiceMistakeCount++;
        updatePracticeScore();

        practiceResult.classList.remove("correct");
        practiceResult.classList.add("error");

        practiceResultMessage.textContent =
            "Incorrect!";
    }

    practiceNextBtn.classList.add("visible");

    practiceNextBtn.focus();
}

function nextPracticeStudent() {
    if (!state.practiceActive) {
        return;
    }

    if (
        state.practiceIndex >=
        state.practiceStudents.length - 1
    ) {
        if (!state.practiceMistakes.length) {
            finishPracticeMode();
            return;
        }

        state.practiceStudents =
            shuffleStudents(state.practiceMistakes);
        state.practiceMistakes = [];
        state.practiceRound++;
        state.practiceIndex = 0;
        renderPracticeStudent();
        return;
    }

    state.practiceIndex++;
    renderPracticeStudent();
}

function finishPracticeMode() {
    state.practiceActive = false;
    state.practiceStudents = [];
    state.practiceMistakes = [];
    state.practiceMistakeCount = 0;
    state.practiceTotalStudents = 0;
    state.practiceRound = 1;
    state.practiceIndex = 0;

    practiceView.classList.remove("visible");
    cardsContainer.style.display = "grid";

    renderStudents();
}

function exitPracticeMode() {
    if (!state.practiceActive) {
        return;
    }

    finishPracticeMode();
}

practiceModeBtn.addEventListener(
    "click",
    enterPracticeMode
);

practiceSubmitBtn.addEventListener(
    "click",
    submitPracticeAnswer
);

practiceNextBtn.addEventListener(
    "click",
    nextPracticeStudent
);

practiceInput.addEventListener(
    "keydown",
    event => {
        if (event.key !== "Enter") {
            return;
        }

        event.preventDefault();

        if (practiceSubmitBtn.disabled) {
            nextPracticeStudent();
        } else {
            submitPracticeAnswer();
        }
    }
);

/* =========================================================
   Event listeners
   ========================================================= */

selectFolderBtn.addEventListener(
    "click",
    selectPicturesFolder
);

folderInput.addEventListener(
    "change",
    () => loadPicturesFolder(folderInput.files)
);

searchInput.addEventListener(
    "input",
    () => {
        if (state.practiceActive) {
            exitPracticeMode();
        }

        renderStudents();
    }
);

sortSelect.addEventListener(
    "change",
    () => {
        if (state.practiceActive) {
            exitPracticeMode();
        }

        renderStudents();
    }
);

/* =========================================================
   Startup
   ========================================================= */

updateGroupCardStates();

window.addEventListener("pagehide", () => state.imageUrls.forEach(url => URL.revokeObjectURL(url)));
