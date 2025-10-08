let imageContainer = document.getElementById("CreateImage");
for(i = 1; i < 10; i++) {
  imageContainer.innerHTML += "<img src='../Static/Images/uploads/Bmw/X82012/" + i + ".jpg'" + "class='image image" + i + "'" + ">";
  let image = document.querySelector(".image" + i);
//   if (image.width == 0){
    if(image.style.width > 0){ 
    console.log('Works');
    }
}


let images = document.querySelectorAll(".image");

for(i = 0; i < images.length; i++) {
    print(images.innerHTML);
}