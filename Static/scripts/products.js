let range = document.getElementById("range");
let output = document.getElementById("output");
let yearrange = document.getElementById("yearrange");
let yearoutput = document.getElementById("yearoutput");
let productcard = document.querySelectorAll("#imagecreation");
let extensions = document.querySelectorAll("#extension");
let brand = document.querySelectorAll("#brandname");
let carFolder = document.querySelectorAll("#carname");

// output.innerHTML = "&#8377;" + range.value;
// yearoutput.innerHTML = yearrange.value;

// range.addEventListener("change", function () {
//   output.innerHTML = "&#8377;" + range.value;
// });

// yearrange.addEventListener("change", function () {
//   console.log(yearrange.value);
//   yearoutput.innerHTML = yearrange.value;
// });

for (let i = 0; i < extensions.length; i++) {
  let extension = extensions[i].value;
  let mod = extension.replace(/[^a-zA-Z0-9 ]/g, "");
  let seperate = [];
  let addedExtension = "";
  let conquerExtension = [];
  console.log(mod);
  for (j = 0; j < mod.length; j++) {
    if (mod[j] == " ") {
      continue;
    } else {
      seperate.push(mod[j]);
    }
  }
  for (let k = 0; k < seperate.length; k++) {
    addedExtension += seperate[k];
    if (
      addedExtension == "jpg" ||
      addedExtension == "png" ||
      addedExtension == "jpeg" ||
      addedExtension == "svg" ||
      addedExtension == "jfif"
    ) {
      conquerExtension.push(addedExtension);
      addedExtension = "";
    } else {
      continue;
    }
  }
  console.log(seperate);
  console.log(conquerExtension[0]);
  let box = document.createElement("img");
  box.src = `/static/Images/uploads/${brand[i].value}/${carFolder[i].value}/1.${conquerExtension[0]}`;
  // box.src = `{{url_for('Static', filename='Images/uploads/${brand[i].value}/${carFolder[i].value}/1.${conquerExtension[0]}'}}`
  productcard[i].appendChild(box);
  console.log(productcard.length);
  // productcard[i].innerHTML += `<img src="{{url_for('static', filename='Images/uploads/' + i[1] + '/' + i[0] + '/' + '1.' + ${conquerExtension[0]})}}" alt=""><h6>{{ i[16] }}</h6><p>{{ i[1] }}</p><button><a href="{{ '/products/%s' %i[0] }}">Click HERE</a></button>`
}

/**/
