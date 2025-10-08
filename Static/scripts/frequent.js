const userProfile = document.getElementById('profileRing');
const contextMenu = document.getElementById('userprofile');

console.log(userProfile, contextMenu);

userProfile.addEventListener('click', function(){
    contextMenu.classList.toggle('active');
});

// userProfile.addEventListener('mouseover', function(){
//         contextMenu.classList.toggle('active');
//     });
    
//     userProfile.addEventListener('mouseout', function(){
//         contextMenu.classList.toggle('active');
// });