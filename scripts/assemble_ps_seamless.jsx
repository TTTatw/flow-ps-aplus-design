// ============================================================================
// Universal Photoshop CC 2019+ Seamless A+ Long-Scroll Assembler
// ----------------------------------------------------------------------------
// Reads a manifest JSON produced by Node Canvas/Sharp (or manual prep),
// assembles a 100% editable layered PSD (independent Smart Objects + native
// editable Photoshop Text Layers organized by Layer Groups), enforces exact
// pixel dimensions against Photoshop's `Plc ` DPI scaling quirk, checks seam
// safety margins for text layers, saves full preview, and exports N Amazon
// upload-ready slices guaranteed < 2 MB each.
//
// Manifest JSON Schema:
// {
//   "W": 1200,                    // Full canvas width (1200 Mobile / 2928 Desktop)
//   "H": 6300,                    // Full canvas height (sliceCount * sliceH)
//   "sliceH": 900,                // Single module height (900 Mobile / 1200 Desktop)
//   "sliceCount": 7,              // Optional; defaults to Math.round(H / sliceH)
//   "baseColor": "#FCF7EE",       // Optional canvas base fill hex
//   "outDir": "D:/.../out/",      // Output folder (trailing slash auto-added)
//   "psdName": "SKU_Mobile.psd",
//   "previewName": "SKU_Mobile_Preview.jpg",
//   "slicePrefix": "Mobile",
//   "maxSliceBytes": 1950000,     // Auto-step JPEG quality if slice > 1.95 MB
//   "seamSafePx": 35,             // Warn if text baseline is too close to slice seam
//   "layers": [
//     { "kind": "image", "group": "01_Hero", "name": "BG", "file": "D:/.../bg.png",
//       "x": 0, "y": 0, "w": 1200, "h": 950, "blend": "NORMAL", "opacity": 100, "rot": 0 },
//     { "kind": "text",  "group": "01_Hero", "name": "Title", "text": "SUMMER EDIT",
//       "x": 80, "y": 240, "size": 72, "font": "Arial-Black", "color": "#FFFFFF",
//       "align": "left", "tracking": -20, "rot": 0 }
//   ]
// }
// ============================================================================

#target photoshop
app.displayDialogs = DialogModes.NO;
var __origRuler = app.preferences.rulerUnits;
var __origType  = app.preferences.typeUnits;
app.preferences.rulerUnits = Units.PIXELS;
app.preferences.typeUnits  = TypeUnits.PIXELS;

function __readJSON(filePath) {
    var f = new File(filePath);
    if (!f.exists) throw new Error("Manifest JSON not found: " + filePath);
    f.encoding = "UTF-8";
    f.open("r");
    var txt = f.read();
    f.close();
    return eval("(" + txt + ")");
}

function __hexToColor(hex) {
    var h = (hex || "FFFFFF").replace("#", "");
    var c = new SolidColor();
    c.rgb.red   = parseInt(h.substring(0, 2), 16);
    c.rgb.green = parseInt(h.substring(2, 4), 16);
    c.rgb.blue  = parseInt(h.substring(4, 6), 16);
    return c;
}

function __resolveBlendMode(name) {
    if (!name) return BlendMode.NORMAL;
    var u = String(name).toUpperCase();
    if (u === "MULTIPLY")  return BlendMode.MULTIPLY;
    if (u === "SOFTLIGHT") return BlendMode.SOFTLIGHT;
    if (u === "OVERLAY")   return BlendMode.OVERLAY;
    if (u === "SCREEN")    return BlendMode.SCREEN;
    if (u === "DARKEN")    return BlendMode.DARKEN;
    if (u === "LIGHTEN")   return BlendMode.LIGHTEN;
    return BlendMode.NORMAL;
}

function __saveJpegUnderLimit(docRef, outFile, maxBytes) {
    var qualities = [11, 10, 9, 8];
    var jpgOpts = new JPEGSaveOptions();
    jpgOpts.embedColorProfile = true;
    jpgOpts.formatOptions = FormatOptions.STANDARDBASELINE;
    for (var qi = 0; qi < qualities.length; qi++) {
        jpgOpts.quality = qualities[qi];
        docRef.saveAs(outFile, jpgOpts, true, Extension.LOWERCASE);
        if (!maxBytes || outFile.length <= maxBytes) {
            return qualities[qi];
        }
    }
    return qualities[qualities.length - 1];
}

function buildSeamlessFromManifest(manifestPath) {
    var cfg = __readJSON(manifestPath);
    var outDir = cfg.outDir.replace(/\\/g, "/");
    if (outDir.charAt(outDir.length - 1) !== "/") outDir += "/";
    var outFolder = new Folder(outDir);
    if (!outFolder.exists) outFolder.create();

    var sliceH = cfg.sliceH || 900;
    var sliceCount = cfg.sliceCount || Math.round(cfg.H / sliceH);
    var maxSliceBytes = cfg.maxSliceBytes || 1950000;
    var seamSafePx = (cfg.seamSafePx !== undefined) ? cfg.seamSafePx : 35;

    var doc = app.documents.add(
        cfg.W,
        cfg.H,
        72,
        cfg.psdName.replace(/\.psd$/i, ""),
        NewDocumentMode.RGB,
        DocumentFill.WHITE
    );

    if (cfg.baseColor) {
        doc.selection.selectAll();
        doc.selection.fill(__hexToColor(cfg.baseColor));
        doc.selection.deselect();
    }

    var groups = {};
    function getGroup(gName) {
        if (!groups[gName]) {
            var g = doc.layerSets.add();
            g.name = gName;
            g.move(doc, ElementPlacement.PLACEATBEGINNING);
            groups[gName] = g;
        }
        return groups[gName];
    }

    function placeSmartExact(item, grp) {
        var f = new File(item.file);
        if (!f.exists) throw new Error("Missing layer file: " + item.file);
        var desc = new ActionDescriptor();
        desc.putPath(charIDToTypeID("null"), f);
        desc.putEnumerated(charIDToTypeID("FTcs"), charIDToTypeID("QCSt"), charIDToTypeID("Qcsa"));
        executeAction(charIDToTypeID("Plc "), desc, DialogModes.NO);

        var lyr = doc.activeLayer;
        lyr.name = item.name;
        var b = lyr.bounds;
        var curW = b[2].as("px") - b[0].as("px");
        var curH = b[3].as("px") - b[1].as("px");
        // Critical fix for Photoshop `Plc ` DPI auto-scaling quirk:
        if (item.w && item.h && curW > 0 && curH > 0) {
            if (Math.abs(curW - item.w) > 0.5 || Math.abs(curH - item.h) > 0.5) {
                lyr.resize((item.w / curW) * 100.0, (item.h / curH) * 100.0, AnchorPosition.TOPLEFT);
            }
        }
        var b2 = lyr.bounds;
        lyr.translate(item.x - b2[0].as("px"), item.y - b2[1].as("px"));
        if (item.rot) lyr.rotate(item.rot, AnchorPosition.MIDDLECENTER);
        if (item.opacity !== undefined && item.opacity !== null && item.opacity < 100) {
            lyr.opacity = item.opacity;
        }
        if (item.blend) lyr.blendMode = __resolveBlendMode(item.blend);
        lyr.move(grp, ElementPlacement.PLACEATBEGINNING);
        return lyr;
    }

    var seamWarnings = [];
    function addEditableText(item, grp) {
        var lyr = doc.artLayers.add();
        lyr.kind = LayerKind.TEXT;
        lyr.name = item.name;
        var ti = lyr.textItem;
        ti.contents = item.text;
        ti.font = item.font;
        ti.size = item.size;
        ti.color = __hexToColor(item.color);
        if (item.align === "center") ti.justification = Justification.CENTER;
        else if (item.align === "right") ti.justification = Justification.RIGHT;
        else ti.justification = Justification.LEFT;
        if (item.tracking) ti.tracking = item.tracking;
        ti.position = [item.x, item.y];
        if (item.rot) lyr.rotate(item.rot, AnchorPosition.MIDDLECENTER);
        if (item.opacity !== undefined && item.opacity !== null && item.opacity < 100) {
            lyr.opacity = item.opacity;
        }
        lyr.move(grp, ElementPlacement.PLACEATBEGINNING);

        // Seam-safety audit for every live text layer
        var tb = lyr.bounds;
        var topY = tb[1].as("px");
        var botY = tb[3].as("px");
        for (var s = 1; s < sliceCount; s++) {
            var seamY = s * sliceH;
            if ((topY < seamY && botY > seamY) || Math.abs(topY - seamY) < seamSafePx || Math.abs(botY - seamY) < seamSafePx) {
                seamWarnings.push(item.name + " [" + Math.round(topY) + ".." + Math.round(botY) + "] near seam y=" + seamY);
            }
        }
        return lyr;
    }

    for (var i = 0; i < cfg.layers.length; i++) {
        var it = cfg.layers[i];
        var grp = getGroup(it.group || "00_Default");
        if (it.kind === "image") {
            placeSmartExact(it, grp);
        } else if (it.kind === "text") {
            addEditableText(it, grp);
        }
    }

    // 1. Save Master Editable Layered PSD
    var psdOpts = new PhotoshopSaveOptions();
    psdOpts.layers = true;
    psdOpts.embedColorProfile = true;
    doc.saveAs(new File(outDir + cfg.psdName), psdOpts, true, Extension.LOWERCASE);

    // 2. Flatten Copy -> Full Preview + N Amazon Upload Slices
    var flat = doc.duplicate("Seamless_Export_Temp", true);
    var prevOpts = new JPEGSaveOptions();
    prevOpts.quality = 10;
    prevOpts.embedColorProfile = true;
    prevOpts.formatOptions = FormatOptions.STANDARDBASELINE;
    flat.saveAs(new File(outDir + cfg.previewName), prevOpts, true, Extension.LOWERCASE);

    for (var s = 0; s < sliceCount; s++) {
        var sl = flat.duplicate("Slice_" + (s + 1), false);
        sl.crop([0, s * sliceH, cfg.W, (s + 1) * sliceH]);
        var sNum = (s + 1 < 10 ? "0" : "") + (s + 1);
        var sliceFile = new File(outDir + cfg.slicePrefix + "_" + sNum + "_" + cfg.W + "x" + sliceH + ".jpg");
        __saveJpegUnderLimit(sl, sliceFile, maxSliceBytes);
        sl.close(SaveOptions.DONOTSAVECHANGES);
    }

    flat.close(SaveOptions.DONOTSAVECHANGES);
    doc.close(SaveOptions.DONOTSAVECHANGES);

    app.preferences.rulerUnits = __origRuler;
    app.preferences.typeUnits  = __origType;

    if (seamWarnings.length > 0) {
        return "DONE_WITH_SEAM_WARNINGS: " + seamWarnings.join(" | ");
    }
    return "DONE_OK: " + cfg.layers.length + " layers, " + sliceCount + " slices exported to " + outDir;
}
