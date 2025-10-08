let extensions = document.querySelectorAll("#extensions");
let imgpath = document.querySelectorAll("#imgpath");
let productData = document.querySelectorAll("#product-data");
let carbox = document.getElementById("featuredContainer");

let count = 0;
let iconname = ["ac", "engine", "fuel", "spark"];
console.log(Math.ceil(productData.length / 4));
for (let j = 0; j < Math.ceil(productData.length / 4); j++) {
  let productgroup = document.createElement("div");
  productgroup.className = "productSet";
  for (let i = 0; i < 4; i++) {
    const data = productData[i + count];
    if (data == undefined) {
      break;
    }
    let cardata = data.innerHTML
      .slice(1, -1)
      .split(",")
      .map((value) => value.trim());
    let specdetails = ["AC", cardata[8], cardata[20], cardata[21]];
    console.log(specdetails);
    let productcard = document.createElement("div");
    productcard.className = "product";
    let img = document.createElement("img");
    img.id = "featuredImage";
    let carname = document.createElement("h2");
    carname.innerHTML = cardata[16];
    let characteristics = document.createElement("div");
    characteristics.className = "characteristics";
    for (let m = 0; m < iconname.length; m++) {
      let iconcontainer = document.createElement("div");
      let iconimg = document.createElement("img");
      iconimg.src = `static/Images/website/HomePage icons/${iconname[m]}.svg`;
      let p = document.createElement("p");
      p.innerHTML = specdetails[m];
      iconcontainer.appendChild(iconimg);
      iconcontainer.appendChild(p);
      characteristics.appendChild(iconcontainer);
    }
    let button = document.createElement("button");
    button.innerHTML = "Buy";
    button.id = "btn";
    productcard.appendChild(img);
    productcard.appendChild(carname);
    productcard.appendChild(characteristics);
    productcard.appendChild(button);
    productgroup.appendChild(productcard);
  }
  count = count + 4;
  carbox.appendChild(productgroup);
  console.log(count);
}

const images = document.querySelectorAll("#featuredImage");

for (let i = 0; i < extensions.length; i++) {
  let extension = JSON.parse(extensions[i].innerHTML);
  images[i].src = `${imgpath[i].innerHTML.replace("S", "s")}1.${extension[i]}`;
  console.log(imgpath[i]);
  console.log(extension);
}
