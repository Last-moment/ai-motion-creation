// Cyaegha | New reconstruction from the original 39-shot online edit list.
(function () {
    var data = {
  "provenance": "从 1440p120 制作时的 60 fps 合成表恢复。按镜头保留原版起点和独立替换范围。",
  "edit": {
    "fps": 60,
    "frames": 8537,
    "defaultWidth": 2560,
    "defaultHeight": 1440
  },
  "ranges": [
    {
      "id": "first",
      "start": 0,
      "end": 373,
      "title": "first",
      "note": "main | [0, 373)"
    },
    {
      "id": "ivory",
      "start": 373,
      "end": 525,
      "title": "ivory",
      "note": "main | [373, 525)"
    },
    {
      "id": "vault",
      "start": 525,
      "end": 715,
      "title": "vault",
      "note": "main | [525, 715)"
    },
    {
      "id": "vesper",
      "start": 715,
      "end": 839,
      "title": "vesper",
      "note": "main | [715, 839)"
    },
    {
      "id": "portrait",
      "start": 839,
      "end": 1093,
      "title": "portrait",
      "note": "main | [839, 1093)"
    },
    {
      "id": "number",
      "start": 1093,
      "end": 1237,
      "title": "number",
      "note": "main | [1093, 1237)"
    },
    {
      "id": "intro",
      "start": 1237,
      "end": 1525,
      "title": "intro",
      "note": "main | [1237, 1525)"
    },
    {
      "id": "mark",
      "start": 1525,
      "end": 1813,
      "title": "mark",
      "note": "main | [1525, 1813)"
    },
    {
      "id": "vinyl",
      "start": 1813,
      "end": 1957,
      "title": "vinyl",
      "note": "main | [1813, 1957)"
    },
    {
      "id": "goblet",
      "start": 1957,
      "end": 2101,
      "title": "goblet",
      "note": "main | [1957, 2101)"
    },
    {
      "id": "eclipse",
      "start": 2101,
      "end": 2389,
      "title": "eclipse",
      "note": "main | [2101, 2389)"
    },
    {
      "id": "sky",
      "start": 2389,
      "end": 2677,
      "title": "sky",
      "note": "main | [2389, 2677)"
    },
    {
      "id": "opera",
      "start": 2677,
      "end": 2965,
      "title": "opera",
      "note": "main | [2677, 2965)"
    },
    {
      "id": "paper",
      "start": 2965,
      "end": 3253,
      "title": "paper",
      "note": "main | [2965, 3253)"
    },
    {
      "id": "memory",
      "start": 3253,
      "end": 3541,
      "title": "memory",
      "note": "main | [3253, 3541)"
    },
    {
      "id": "weight",
      "start": 3541,
      "end": 3829,
      "title": "weight",
      "note": "main | [3541, 3829)"
    },
    {
      "id": "wind",
      "start": 3829,
      "end": 4153,
      "title": "wind",
      "note": "main | [3829, 4153)"
    },
    {
      "id": "eyes",
      "start": 4153,
      "end": 4405,
      "title": "eyes",
      "note": "Iris | [4153, 4405)"
    },
    {
      "id": "grove",
      "start": 4405,
      "end": 4621,
      "title": "grove",
      "note": "main | [4405, 4621)"
    },
    {
      "id": "hortus",
      "start": 4621,
      "end": 4922,
      "title": "hortus",
      "note": "rev | [4621, 4922)"
    },
    {
      "id": "sped",
      "start": 4922,
      "end": 5269,
      "title": "sped",
      "note": "Overleaf | [4922, 5269)"
    },
    {
      "id": "folio",
      "start": 5269,
      "end": 5557,
      "title": "folio",
      "note": "main | [5269, 5557)"
    },
    {
      "id": "prints",
      "start": 5557,
      "end": 5761,
      "title": "prints",
      "note": "main | [5557, 5761)"
    },
    {
      "id": "count",
      "start": 5761,
      "end": 5846,
      "title": "count",
      "note": "Lacquer.dive | [5761, 5846)"
    },
    {
      "id": "flight",
      "start": 5846,
      "end": 5892,
      "title": "flight",
      "note": "Nacre.dive | [5846, 5892)"
    },
    {
      "id": "entry",
      "start": 5892,
      "end": 5921,
      "title": "entry",
      "note": "Lattice.dive | [5892, 5921)"
    },
    {
      "id": "back",
      "start": 5921,
      "end": 5972,
      "title": "back",
      "note": "Nacre.dive | [5921, 5972)"
    },
    {
      "id": "return",
      "start": 5972,
      "end": 6001,
      "title": "return",
      "note": "Lattice.dive | [5972, 6001)"
    },
    {
      "id": "axis",
      "start": 6001,
      "end": 6307,
      "title": "axis",
      "note": "Glide.dive | [6001, 6307)"
    },
    {
      "id": "look",
      "start": 6307,
      "end": 6655,
      "title": "look",
      "note": "Glide.dive | [6307, 6655)"
    },
    {
      "id": "sign",
      "start": 6655,
      "end": 6661,
      "title": "sign",
      "note": "Nacre.dive | [6655, 6661)"
    },
    {
      "id": "hall",
      "start": 6661,
      "end": 6905,
      "title": "hall",
      "note": "Lattice.loom | [6661, 6905)"
    },
    {
      "id": "gold",
      "start": 6905,
      "end": 6943,
      "title": "gold",
      "note": "Cadence.loom | [6905, 6943)"
    },
    {
      "id": "lane",
      "start": 6943,
      "end": 7069,
      "title": "lane",
      "note": "Lattice.loom | [6943, 7069)"
    },
    {
      "id": "silver",
      "start": 7069,
      "end": 7105,
      "title": "silver",
      "note": "Overleaf.loom | [7069, 7105)"
    },
    {
      "id": "lace",
      "start": 7105,
      "end": 7429,
      "title": "lace",
      "note": "Lattice.loom | [7105, 7429)"
    },
    {
      "id": "book",
      "start": 7429,
      "end": 7861,
      "title": "book",
      "note": "Lattice.loom | [7429, 7861)"
    },
    {
      "id": "after",
      "start": 7861,
      "end": 8149,
      "title": "after",
      "note": "main | [7861, 8149)"
    },
    {
      "id": "coda",
      "start": 8149,
      "end": 8537,
      "title": "coda",
      "note": "main | [8149, 8537)"
    }
  ],
  "cues": []
};

    var edit = data.edit, fps = edit.fps, duration = edit.frames / fps;
    var project = app.project;
    if (!project) {
        alert("请先打开或新建一个 After Effects 项目。");
        return;
    }

    function indexText(index) {
        return index < 10 ? "0" + index : String(index);
    }

    // Each trimmed layer retains the original film's zero point and edit handles.
    function addCut(master, source, first, stop, name, label) {
        var layer = master.layers.add(source);
        layer.name = name;
        layer.label = label;
        layer.startTime = 0;
        layer.inPoint = first / fps;
        layer.outPoint = stop / fps;
        return layer;
    }

    function buildCuts(master, source) {
        var cursor = 0, gap = 0;
        var i, j, item, cue, name, block, layer;
        for (i = 0; i < data.ranges.length; i++) {
            item = data.ranges[i];
            if (cursor < item.start) {
                addCut(master, source, cursor, item.start, "间段 " + indexText(++gap), 0);
            }
            name = indexText(i + 1) + "  " + item.title;
            block = new MarkerValue(name);
            block.duration = (item.end - item.start) / fps;
            master.markerProperty.setValueAtTime(item.start / fps, block);
            layer = addCut(master, source, item.start, item.end, name, (i % 2) ? 9 : 11);
            layer.comment = item.note;
            for (j = 0; j < data.cues.length; j++) {
                cue = data.cues[j];
                if (cue.range == item.id) {
                    layer.property("ADBE Marker").setValueAtTime(cue.frame / fps, new MarkerValue(cue.title));
                }
            }
            cursor = item.end;
        }
        if (cursor < edit.frames) {
            addCut(master, source, cursor, edit.frames, "尾段", 0);
        }
    }

    var movie = null;
    if (confirm("选择本地完整版视频作为参考？\n选“否”或关闭文件选择框可创建无素材时间线。")) {
        movie = File.openDialog("选择从全片零点开始的视频");
    }
    app.beginUndoGroup("Cyaegha | 新建全片剪辑时间线");
    try {
        var folder = project.items.addFolder("Cyaegha | 全片剪辑重建");
        var clip = null, width = edit.defaultWidth, height = edit.defaultHeight, aspect = 1;
        var message = "";
        if (movie) {
            try {
                var options = new ImportOptions(movie);
                options.sequence = false;
                var imported = project.importFile(options);
                imported.parentFolder = folder;
                if (imported.hasVideo && imported.mainSource && !imported.mainSource.isStill) {
                    clip = imported;
                    width = clip.width;
                    height = clip.height;
                    aspect = clip.pixelAspect;
                    if (Math.abs(clip.duration - duration) > 1 / fps) {
                        message = "视频时长和记录相差超过一帧。请检查起点、帧率和尾段，脚本保留原播放速度。";
                    }
                } else {
                    message = "所选文件没有活动视频轨，已创建空白来源合成。";
                }
            } catch (error) {
                message = "视频导入失败，已创建空白来源合成。\n" + String(error);
            }
        }
        var source = project.items.addComp("01 | SOURCE", width, height, aspect, duration, fps);
        source.parentFolder = folder;
        source.displayStartTime = 0;
        source.comment = "把从全片零点开始的本地视频放在这里。";
        if (clip) {
            var film = source.layers.add(clip);
            film.startTime = 0;
            film.inPoint = 0;
            film.outPoint = Math.min(clip.duration, duration);
        }
        var master = project.items.addComp("02 | Cyaegha Cut 39", width, height, aspect, duration, fps);
        master.parentFolder = folder;
        master.displayStartTime = 0;
        master.comment = data.provenance;
        buildCuts(master, source);
        master.openInViewer();
        if (message) { alert(message); }
    } catch (error) {
        alert("重建中断。可撤销本次新建的项目项。\n" + String(error));
    } finally {
        app.endUndoGroup();
    }
}());
