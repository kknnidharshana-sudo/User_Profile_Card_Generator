const form = document.getElementById("profileForm");

const message = document.getElementById("message");
const profileCard = document.getElementById("profileCard");

const profileName = document.getElementById("profileName");
const profileBio = document.getElementById("profileBio");
const profileImage = document.getElementById("profileImage");

form.addEventListener("submit", async function(event) {
    event.preventDefault();

    message.textContent = "Generating profile...";
    profileCard.hidden = true;

    const name = document.getElementById("name").value.trim();
    const bio = document.getElementById("bio").value.trim();
    const image_url = document.getElementById("image_url").value.trim();

    try {
        const response = await fetch("/profile", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                name: name,
                bio: bio,
                image_url: image_url
            })
        });

        const result = await response.json();

        if (!response.ok) {
            const errors = result.errors || {};
            throw new Error(Object.values(errors).join(" "));
        }

        profileName.textContent = result.name;
        profileBio.textContent = result.bio;

        profileImage.onerror = function() {
            profileImage.removeAttribute("src");
            message.textContent = "Profile generated, but the image could not be loaded.";
        };

        profileImage.src = result.image_url;

        profileCard.hidden = false;
        message.textContent = "Profile generated successfully!";

    } catch (error) {
        message.textContent = error.message;
    }
});