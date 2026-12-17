// Cyaegha | Reconstruction from the 2D study windows. No original AE layers.
// The embedded data mirrors timing.json. No external libraries or JSON parser needed.
(function () {
    var data =
{
  "title": "Cyaegha · 二维转场研习时间线",
  "provenance": "按《Cyaegha》复盘资料新建。12 段来自 2D Study 页面的整数 a、b 帧。人声与星轨按笔记时刻取最近帧，银色通道使用明确的剪辑帧号。",
  "frameConvention": "从 0 起计，区间 [start, end) 含起点、止于终点前一帧。所有标记均使用全片剪辑帧。",
  "edit": {
    "fps": 60,
    "frames": 8537,
    "defaultWidth": 2560,
    "defaultHeight": 1440
  },
  "movie": {
    "fps": 120,
    "frames": 17074
  },
  "ranges": [
    {"id":"leaves","start":913,"end":1075,"title":"斜切开场","note":"斜缝露眼，前景掠过时换入浅色人像。"},
    {"id":"glyphs","start":1075,"end":1255,"title":"三片合字","note":"中片先合，两侧追上，同一位置读清倒数。"},
    {"id":"sleeve","start":1597,"end":1885,"title":"唱片滑出","note":"花心交给眼部花饰，封套停稳后唱片滑出。"},
    {"id":"voices","start":2965,"end":3271,"title":"四声 Hey","note":"纸页提早一拍启动，每声 Hey 换一个视觉焦点。"},
    {"id":"iris","start":4252,"end":4369,"title":"虹膜里的花园","note":"拱门先在虹膜中出现，沿原轴线进入花园。"},
    {"id":"card","start":5215,"end":5359,"title":"飞牌落入画册","note":"对齐卡片边缘和人物朝向，满幅时换到画册。"},
    {"id":"fan","start":5503,"end":5701,"title":"人像变成扇面","note":"沿手臂打开扇面，纸上动作持续。"},
    {"id":"type","start":5755,"end":5881,"title":"从 GO 冲进红廊","note":"HERE、WE、GO 分别占 11、6、18 帧，字后斜线接到廊壁。"},
    {"id":"fold","start":7051,"end":7123,"title":"银色通道","note":"核心动作在 [7069, 7105)，四组各 9 帧，共用一个消失点。"},
    {"id":"print","start":7375,"end":7591,"title":"拼版收线","note":"人物拼版收成横线，经过手和眼的特写后冲入星轨。"},
    {"id":"tint","start":7861,"end":8014,"title":"同一手势换色","note":"沿青线走到指尖，暖红色接住手势，再回到眼睛。"},
    {"id":"home","start":8077,"end":8275,"title":"唱片归位","note":"花朵对齐盘心，唱片归位，镜头拉远。"}
  ],
  "cues": [
    {"frame":2965,"range":"voices","title":"起页 1"},
    {"frame":2983,"range":"voices","title":"Hey 1 · 眼与问号"},
    {"frame":3037,"range":"voices","title":"起页 2"},
    {"frame":3055,"range":"voices","title":"Hey 2 · 手与花"},
    {"frame":3109,"range":"voices","title":"起页 3"},
    {"frame":3127,"range":"voices","title":"Hey 3 · 花与眼"},
    {"frame":3181,"range":"voices","title":"起页 4"},
    {"frame":3199,"range":"voices","title":"Hey 4 · 人像展开"},
    {"frame":7069,"range":"fold","title":"方口"},
    {"frame":7078,"range":"fold","title":"上下分开"},
    {"frame":7087,"range":"fold","title":"亮面抽空"},
    {"frame":7096,"range":"fold","title":"八向打开"},
    {"frame":7573,"range":"print","title":"眼睛接入星轨"}
  ]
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
    app.beginUndoGroup("Cyaegha | 新建研习时间线");
    try {
        var folder = project.items.addFolder("Cyaegha | 研习重建");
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
        var master = project.items.addComp("02 | Cyaegha Study", width, height, aspect, duration, fps);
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
