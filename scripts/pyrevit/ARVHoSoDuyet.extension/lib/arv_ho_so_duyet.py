# -*- coding: utf-8 -*-
# Nút "Hồ sơ đã duyệt" (người dùng yêu cầu 2026-11-13: "sinh ra 1 nút để lúc ấn có thể chuyển những gì đã trình bày –
# chống thấm, chống cháy lan, lan can louver, định vị cửa – vào file chính").
#
# Extension RIÊNG ARVHoSoDuyet.extension (người dùng 2026-11-13: "sinh nút mới ở trên thanh công cụ, đừng động gì đến
# archivina, để t có thể gỡ"): mọi thứ của nút nằm trong extension này; ARVTools.extension (tab Archivina) chỉ được ĐỌC
# và chạy, không sửa. Gỡ nút = bỏ thư mục extension này rồi Reload pyRevit.
#
# Cách làm: KHÔNG chép phần tử từ file duyệt sang (tag / dim bám đối tượng trong file link không chép được giữa 2 file).
# Nút chạy lại đúng các nút HS TKBVTC (Chống thấm, Ngăn cháy lan, Định vị lan can louver, Định vị + tag cửa) trên từng
# mặt bằng, trả lời sẵn hộp thoại "đặt lên bản vẽ" bằng PHƯƠNG ÁN ĐÃ DUYỆT (view template, tỉ lệ, giai đoạn, hạng mục, khổ,
# khung tên, số hiệu, tên bản vẽ) ghi trong lib\ho_so_duyet\<mã>.json. Kết quả = file người dùng đã duyệt.
#
#   - Tag cửa (người dùng 2026-11-13: "bản định vị cửa sắp xếp còn rối mắt"): bảng kiểm có ô chọn kiểu tag.
#     Từ 2026-11-14 (người dùng: "Có, cập nhật" nút này theo cách mới của Archivina) MỌI kiểu chạy đúng lõi của nút
#     Định vị + tag cửa của Archivina (lõi đó = lõi riêng xếp lại đã duyệt 13/11 + phần vách kính): vách kính được tag
#     bằng Mark, cửa đi / cửa sổ NẰM TRONG vách kính không tag và không vào bảng thống kê. Kiểu tag chỉ còn là cách gọi
#     lõi: "mau" / "goc" = family AV-Tag-DOOR; "chu" / "gon" = biến môi trường ARV_TAG_GON; "2o" = bật IN[30] (tag 2 ô
#     kiểu cũ). Lõi riêng lib\loi_rieng\TagCua_xep_lai.py (bản 13/11, CHƯA có phần vách kính) không còn được nạp, file
#     giữ lại để đối chiếu.
#   - Có xoá thì lõi HỎI trước (hộp Yes / No của Revit, từng mặt bằng): mặt bằng định vị cửa đã tag bằng bản trước thì hỏi
#     xoá tag cửa cũ đang nằm trên cửa trong vách kính, và hỏi vẽ lại bảng thống kê cũ trên bản vẽ.
#   - Cấu hình nhận theo tên file đang mở ("nhan_file"); không khớp thì hỏi lại trước khi chạy.
#   - Trước khi chạy: bảng kiểm từng mục (mặt bằng nguồn, view đích, bản vẽ, template, khung tên) → người dùng bấm Chạy.
#     Mục thiếu mặt bằng nguồn không chạy được; mục khác bỏ tích để không làm.
#   - Không xoá, không sửa view template. View đích đã nằm trên bản vẽ: giữ template / tỉ lệ đang có, lõi chỉ bổ sung
#     phần còn thiếu (các lõi "bấm lại không trùng").
#   - Kết quả nhận diện CAD của lần duyệt (lib\ho_so_duyet\<mã>\cad\) được chép vào thư mục đệm của lõi nếu ở đó chưa có
#     → không phải chạy lại AutoCAD; DWG / script nhận diện đã đổi thì khoá đệm khác, lõi tự nhận diện lại.
#   - Hoàn tác: cả lần bấm gom 1 TransactionGroup = 1 mục Undo (thử 2026-11-13: Revit 2027.3 cho đổi view khi group
#     đang mở; nếu không đổi được thì gom group, đổi view, mở group mới → mỗi tầng 1 mục Undo).
#   - Log đầy đủ: Documents\ARV_Logs\ho_so_duyet\ho_so_duyet_<giờ>.txt
# Biến môi trường chỉ dùng khi thử nền: ARV_HO_SO_DUYET_LOG (thư mục log gốc), ARV_HOI_ANH (vẽ bảng kiểm ra PNG, coi như
# bấm Chạy), ARV_HO_SO_DUYET_KHONG_NHOM=1 (không dùng TransactionGroup), ARV_HO_SO_DUYET_CHI = "<view>|<nút>;..." (chỉ
# chạy các mục đó), ARV_HO_SO_DUYET_TAG = mau / chu / gon / 2o / goc (kiểu tag thay lựa chọn trong bảng),
# ARV_HO_SO_DUYET_LUU = 1 / 0 (ô "Lưu file sau mỗi mục" thay lựa chọn trong bảng).
#
# Thêm 2026-11-30 (G19 Side; người dùng sau lượt 4: "hãy tạo 1 nút để t bấm 1 cái là các bản vẽ đã làm chuyển sang file
# chính của t") – các hồ sơ cũ (HQV) chạy như trước:
#   - "them_in" / "khong_dung_cad" của mục mặt bằng (như agent hs-tkbvtc): ô nhập thêm của lõi, vd. IN[21] = Không dùng
#     CAD link (Chống thấm / Ngăn cháy lan).
#   - "chi_tiet_cua": mỗi nhóm = 1 lần bấm nút Chi tiết cửa (Archivina) với danh sách đối tượng đã duyệt (Mark vách kính /
#     Type Mark cửa + loại + tầng + id lúc duyệt). Nút tìm lại từng đối tượng trong file đang mở (đúng id → cùng Mark cùng
#     tầng cùng loại → cùng Mark), truyền IN[0] cho lõi; không tìm thấy thì liệt kê. Cửa Fire Rating / thang máy / louver
#     lõi tự bỏ qua như lúc duyệt; loại đã có chi tiết thì lõi không làm lại.
#   - "dat_mark_vk" (hồ sơ của FILE LINK, vd. G19_A_B2-L2): đặt Mark vách kính đúng như bản chép link đã duyệt – tìm vách theo
#     id, kiểm loại / dài / cao / vị trí; chỉ đặt khi Mark trống, Mark khác thì giữ nguyên và báo. Không sửa gì khác.
#   - Ô "Lưu file (Save) sau mỗi mục": mỗi mục 1 TransactionGroup rồi doc.Save() (file local / file thường; không
#     Synchronize). Chạy chi tiết cửa mất nhiều giờ – Revit dừng giữa chừng thì mở lại bấm tiếp, mục đã xong không làm lại.
#   - Lõi Chi tiết cửa nạp CÓ VÁ (va_loi_ctc, chỉ lúc chạy qua nút này, file Archivina không đổi): tìm bản vẽ có lưới ô /
#     khung tên theo OwnerViewId thay cho FilteredElementCollector(doc, <bản vẽ>.Id) – cách cũ bắt Revit dựng lại hình mọi
#     bản vẽ của model (36 phút / nhóm ở G19 Side) rồi treo vì hết RAM.
import io
import os
import re
import sys
import json
import glob
import shutil
import datetime
import traceback
import unicodedata

import clr
clr.AddReference("RevitAPI")
clr.AddReference("RevitAPIUI")
import Autodesk.Revit.DB as DB
import Autodesk.Revit.UI as UI

import arv_hoi_sheet

_HERE = os.path.dirname(os.path.abspath(__file__))
THU_MUC_CAU_HINH = os.path.join(_HERE, "ho_so_duyet")
TIEU_DE = u"Hồ sơ đã duyệt"

# Nút HS TKBVTC chạy được trong hồ sơ đã duyệt. ham: hàm hỏi trong arv_hoi_sheet (bị thay bằng câu trả lời đã duyệt);
# dich / in_tpl / in_tl: chỉ số IN như arv_hoi_sheet._doi_in; in_log + log: ô thư mục log của lõi + tên thư mục mặc định
NUT = {
    "ChongTham": {"nhan": u"Chống thấm", "tu_khoa": u"chong tham", "ten_goc": u"MẶT BẰNG CHỐNG THẤM",
                  "ham": "hoi_chong_tham", "dich": 0, "in_tpl": 19, "in_tl": 20, "in_log": 6, "log": "chong_tham",
                  "hoi_chon": True},
    "NganChay": {"nhan": u"Ngăn cháy lan", "tu_khoa": u"chay lan", "ten_goc": u"MẶT BẰNG NGĂN CHÁY LAN",
                 "ham": "hoi_ngan_chay", "dich": 0, "in_tpl": 19, "in_tl": 20, "in_log": 5, "log": "ngan_chay",
                 "hoi_chon": True},
    "LanCanLouver": {"nhan": u"Định vị lan can, louver", "tu_khoa": u"dinh vi lan can",
                     "ten_goc": u"MẶT BẰNG ĐỊNH VỊ LAN CAN, LOUVER", "ham": "hoi_lan_can_louver", "dich": 7,
                     "in_tpl": 25, "in_tl": 26, "in_log": 9, "log": "lan_can_louver"},
    "TagCua": {"nhan": u"Định vị + tag cửa", "tu_khoa": u"dinh vi cua", "ten_goc": u"MẶT BẰNG ĐỊNH VỊ CỬA",
               "ham": "hoi", "in_tpl": 28, "in_tl": 29, "in_log": 10, "log": "tag_cua"},
}
THU_TU = ("ChongTham", "NganChay", "LanCanLouver", "TagCua")
# 2026-11-30: việc không theo mặt bằng (không nằm trong NUT để vòng thay hộp thoại của 4 nút mặt bằng giữ nguyên)
NUT_THEM = {
    "ChiTietCua": {"nhan": u"Chi tiết cửa"},
    "DatMarkVK": {"nhan": u"Đặt Mark vách kính"},
}
CHIA_ID = 10000000000          # id ghép phần tử link = id link instance × CHIA_ID + id phần tử (như lõi Chi tiết cửa)
# Dòng báo cáo của lõi đưa vào bảng tóm tắt (đủ ở file log)
DONG_CHINH = (u"ĐÃ VẼ", u"ĐÃ ĐẶT", u"Đã đặt mặt bằng", u"Đã tag", u"Dùng sheet trống", u"Số hiệu '", u"CẦN XEM LẠI",
              u"LỖI", u"Traceback", u"Phòng ướt theo CAD", u"Trục / hộp kỹ thuật cần hatch", u"Không có ", u"Chưa có ",
              u"Bản xếp lại", u"Kiểu tag", u"Đã đổi ",
              # 2026-11-14: vách kính tag bằng Mark, cửa nằm trong vách kính không tag / không thống kê
              u"Không tag ", u"Đã xoá ", u"Còn ", u"== TAG VÁCH KÍNH", u"đã có tag", u"đã tag ", u"Bảng '",
              # 2026-11-30: chi tiết cửa, đặt Mark vách kính, lưu file
              u"Bỏ qua", u"Tạo sheet mới", u"Đặt vào sheet", u"Type này đã có chi tiết", u"Số cửa / vách kính đã chọn",
              u"Đối tượng:", u"KHÔNG THẤY", u"Mark ", u"Đã lưu", u"Không lưu")


def nhan_nut(nut):
    return (NUT.get(nut) or NUT_THEM.get(nut) or {}).get("nhan", nut)
_DANG = {}          # mục đang chạy (hàm trả lời hộp thoại đọc ở đây)
_TAG_IN = {}        # ô nhập thêm cho nút Định vị + tag cửa theo kiểu tag đang chọn (vd. {30: True} = tag 2 ô kiểu cũ)
# Kiểu tag cửa: (mã, chữ hiện trong bảng kiểm). Từ 2026-11-14 mọi kiểu chạy lõi của Archivina (xem đầu file).
# "mau" = family tag người dùng cấp 2026-11-13 ("áp dụng tag này cho mặt bằng định vị cửa"): lib\tag_rieng\
# AV-Tag-DOOR.rfa (cửa đi, dùng nguyên) + AV-Tag-DOOR_CuaSo.rfa (bản của chính family đó đổi hạng mục sang Window Tags để
# tag cửa sổ, vì family gốc chỉ tag được cửa đi); thiếu file ở đây thì lõi nạp bản cùng tên trong lib\tag_cua của Archivina.
KIEU_TAG = (("mau", u"Tag AV-Tag-DOOR (family bạn cấp, khung nhỏ chỉ mã) – xếp lại; tag cũ của công cụ đổi sang kiểu này"),
            ("chu", u"Chỉ chữ mã, không khung – gọn nhất, tag nằm sát cửa (kích thước xem bảng thống kê)"),
            ("gon", u"Khung 1 ô 10 × 3,5 mm, chỉ mã – xếp lại"),
            ("2o", u"Khung 2 ô mã / rộngXcao – xếp lại"),
            # 2026-11-13 tối: người dùng chốt "Đổi cả Archivina" → lõi Archivina cũng tag AV-Tag-DOOR + xếp lại
            ("goc", u"Như nút Định vị + tag cửa của Archivina (từ 13/11 cũng là tag AV-Tag-DOOR, xếp lại)"))
ENV_TAG = {"chu": "2", "gon": "1"}      # giá trị ARV_TAG_GON cho lõi của Archivina
LOI_TAG_RIENG = os.path.join(_HERE, "loi_rieng", "TagCua_xep_lai.py")      # bản 13/11, không còn nạp (giữ để đối chiếu)
THU_MUC_TAG_RIENG = os.path.join(_HERE, "tag_rieng")
TAG_MAU = {"cua_di": u"AV-Tag-DOOR", "cua_so": u"AV-Tag-DOOR_CuaSo"}      # tên family = tên file .rfa
ENV_TAG_MAU = ("ARV_TAG_FAM_CUA_DI", "ARV_TAG_FAM_CUA_SO", "ARV_TAG_FAM_THU_MUC")


def co_tag_mau():
    """Đủ 2 file family tag trong lib\\tag_rieng của extension này (thiếu thì lõi nạp bản trong lib\\tag_cua của Archivina)."""
    return all(os.path.isfile(os.path.join(THU_MUC_TAG_RIENG, TAG_MAU[k] + u".rfa")) for k in ("cua_di", "cua_so"))


def kieu_tag_dung():
    """Các kiểu tag chọn được (từ 2026-11-14 mọi kiểu chạy lõi của Archivina nên luôn đủ)."""
    return tuple(KIEU_TAG)


def kd(s):
    s = unicodedata.normalize("NFD", u"{}".format(s or u"")).replace(u"đ", u"d").replace(u"Đ", u"D")
    return u"".join(c for c in s if unicodedata.category(c) != "Mn").lower()


def _ten(e):
    return arv_hoi_sheet._ten(e)


def thu_muc_log():
    return os.environ.get("ARV_HO_SO_DUYET_LOG") or os.path.join(os.path.expanduser("~"), "Documents", "ARV_Logs")


# ---------------------------------------------------------------- cấu hình

def doc_cau_hinh():
    """[(đường dẫn, dict)] mọi cấu hình hợp lệ trong lib\\ho_so_duyet\\*.json."""
    ds = []
    for p in sorted(glob.glob(os.path.join(THU_MUC_CAU_HINH, "*.json"))):
        try:
            with io.open(p, "r", encoding="utf-8-sig") as f:
                d = json.load(f)
            if d.get("mat_bang") or d.get("chi_tiet_cua") or d.get("dat_mark_vk"):
                d["_ma"] = os.path.splitext(os.path.basename(p))[0]
                ds.append((p, d))
        except Exception:
            pass
    return ds


def ten_file(doc):
    try:
        if doc.PathName:
            return os.path.basename(doc.PathName)
    except Exception:
        pass
    return u"%s" % doc.Title


def khop(doc, ch):
    t = kd(ten_file(doc))
    return any(kd(k) in t for k in ch.get("nhan_file", []) if k)


def cac_muc(ch):
    """Danh sách mục theo thứ tự chạy: mỗi mặt bằng lần lượt các nút THU_TU. Giá trị = chung < nut < mục."""
    ra = []
    chung = ch.get("chung", {})
    for mb in ch.get("mat_bang", []):
        for nut in THU_TU:
            rieng = (mb.get("viec") or {}).get(nut)
            if rieng is None or nut not in NUT:
                continue
            d = {}
            d.update(chung)
            d.update((ch.get("nut") or {}).get(nut, {}))
            d.update(rieng)
            # 2026-11-30: ô nhập thêm của lõi (như agent hs-tkbvtc); khong_dung_cad = IN[21] Không dùng CAD link
            them = dict((int(k), v) for k, v in (d.get("them_in") or {}).items())
            if d.get("khong_dung_cad") and nut in ("ChongTham", "NganChay"):
                them[21] = True
            ra.append({"view": mb["view"], "nut": nut, "so": (d.get("so") or u"").strip(),
                       "ten": (d.get("ten") or u"").strip(), "tpl": (d.get("template") or u"").strip(),
                       "tl": int(d.get("ti_le") or 0), "gd": d.get("giai_doan") or u"", "hm": d.get("hang_muc") or u"",
                       "kho": d.get("kho") or u"A1", "kt": d.get("khung_ten") or u"", "them_in": them})
    # 2026-11-30: chi tiết cửa – mỗi nhóm 1 lần bấm nút Chi tiết cửa, theo thứ tự trong hồ sơ (sau các mặt bằng)
    for ct in ch.get("chi_tiet_cua", []):
        d = {}
        d.update(chung)
        d.update((ch.get("nut") or {}).get("ChiTietCua", {}))
        d.update(ct)
        ra.append({"view": ct.get("view") or u"", "nut": "ChiTietCua", "so": (d.get("so") or u"").strip(),
                   "ten": (d.get("ten") or u"CHI TIẾT CỬA").strip(), "tpl": u"", "tl": 0,
                   "gd": d.get("giai_doan") or u"", "hm": d.get("hang_muc") or u"", "kho": d.get("kho") or u"A1",
                   "kt": d.get("khung_ten") or u"", "so_vk": (d.get("so_vk") or u"").strip(),
                   "ten_vk": (d.get("ten_vk") or u"CHI TIẾT VÁCH KÍNH").strip(), "nhan": ct.get("nhan") or u"",
                   "doi_tuong": list(ct.get("doi_tuong") or []), "mark_link": (ch.get("link_mark_vk") or {}),
                   "them_in": dict((int(k), v) for k, v in (d.get("them_in") or {}).items())})
    # 2026-11-30: đặt Mark vách kính (hồ sơ của file link) – 1 mục
    if ch.get("dat_mark_vk"):
        ra.append({"view": u"", "nut": "DatMarkVK", "so": u"", "ten": u"", "tpl": u"", "tl": 0, "gd": u"", "hm": u"",
                   "kho": u"", "kt": u"", "nhan": u"%d vách" % len(ch["dat_mark_vk"]), "vach": list(ch["dat_mark_vk"]),
                   "them_in": {}})
    return ra


# ---------------------------------------------------------------- chi tiết cửa / Mark vách kính (2026-11-30)

def _mm(x):
    return DB.UnitUtils.ConvertFromInternalUnits(x, DB.UnitTypeId.Millimeters)


def _la_vach(e):
    try:
        return e is not None and e.GetType().Name == "Wall" and e.CurtainGrid is not None
    except Exception:
        return False


def _loai(e):
    try:
        t = e.Document.GetElement(e.GetTypeId())
        return u"%s : %s" % (getattr(t, "FamilyName", u"") or u"", _ten(t)) if t is not None else u"-"
    except Exception:
        return u"-"


def _khoa(e):
    """("vk", Mark) cho vách kính / ("cua", Type Mark) cho cửa đi, cửa sổ / None – như agent hs-tkbvtc lúc duyệt. Cửa nằm
    trong vách kính không tính (chi tiết theo vách)."""
    try:
        if _la_vach(e):
            p = e.get_Parameter(DB.BuiltInParameter.ALL_MODEL_MARK)
            return ("vk", ((p.AsString() if p else None) or u"").strip())
        if e.Category is None or e.Category.Id.Value not in (int(DB.BuiltInCategory.OST_Doors),
                                                            int(DB.BuiltInCategory.OST_Windows)):
            return None
        try:
            if _la_vach(e.Host):
                return None
        except Exception:
            pass
        t = e.Document.GetElement(e.GetTypeId())
        p = t.get_Parameter(DB.BuiltInParameter.ALL_MODEL_TYPE_MARK) if t is not None else None
        return ("cua", ((p.AsString() if p else None) or u"").strip())
    except Exception:
        return None


class DsCua(object):
    """Danh mục cửa đi / cửa sổ / vách kính của file đang mở + mọi link đã nạp (mỗi file link duyệt 1 lần)."""

    def __init__(self, doc):
        self.doc = doc
        self.cao_do = dict((lv.Name, lv.Elevation) for lv in DB.FilteredElementCollector(doc).OfClass(DB.Level))
        self.links = []
        for li in DB.FilteredElementCollector(doc).OfClass(DB.RevitLinkInstance):
            try:
                if li.GetLinkDocument() is not None:
                    self.links.append(li)
            except Exception:
                pass
        self._bang_doc = {}

    def _bang(self, d):
        k = u"%s|%s" % (d.PathName, d.Title)
        if k not in self._bang_doc:
            b = {}
            for bic in (DB.BuiltInCategory.OST_Doors, DB.BuiltInCategory.OST_Windows, DB.BuiltInCategory.OST_Walls):
                for e in DB.FilteredElementCollector(d).OfCategory(bic).WhereElementIsNotElementType():
                    kh = _khoa(e)
                    if kh and kh[1]:
                        b.setdefault(kh, []).append(e)
            self._bang_doc[k] = b
        return self._bang_doc[k]

    def ung_vien(self, kh):
        """[(phần tử, link instance | None, cao độ tầng trong file đang mở (ft) | None)]"""
        ra = []
        for e in self._bang(self.doc).get(kh, []):
            lv = self.doc.GetElement(e.LevelId)
            ra.append((e, None, lv.Elevation if lv is not None else None))
        for li in self.links:
            ld = li.GetLinkDocument()
            ds = self._bang(ld).get(kh, [])
            if not ds:
                continue
            oz = li.GetTotalTransform().Origin.Z
            for e in ds:
                lv = ld.GetElement(e.LevelId)
                ra.append((e, li, lv.Elevation + oz if lv is not None else None))
        return ra

    def theo_id(self, ig):
        lid, eid = divmod(int(ig), CHIA_ID)
        if not lid:
            return self.doc.GetElement(DB.ElementId(eid)), None
        li = self.doc.GetElement(DB.ElementId(lid))
        try:
            ld = li.GetLinkDocument() if li is not None and li.GetType().Name == "RevitLinkInstance" else None
        except Exception:
            ld = None
        return (ld.GetElement(DB.ElementId(eid)) if ld is not None else None), li

    def tim(self, r):
        """1 đối tượng đã duyệt → (id ghép | None, cách tìm). Thứ tự: đúng id lúc duyệt (cùng Mark + cùng loại) → cùng
        Mark: ưu tiên cùng tầng, cùng loại, rồi id nhỏ."""
        kh = ("vk" if r.get("nhom") == u"Vách kính" else "cua", u"%s" % r["mark"])
        try:
            ig = int(r.get("id_ghep") or 0)
        except Exception:
            ig = 0
        if ig:
            try:
                e, li = self.theo_id(ig)
                if e is not None and _khoa(e) == kh and _loai(e) == r.get("loai"):
                    return ig, u"đúng đối tượng đã duyệt"
            except Exception:
                pass
        uv = self.ung_vien(kh)
        if not uv:
            return None, u"KHÔNG THẤY trong file đang mở và các link đã nạp"
        z = self.cao_do.get(r.get("tang"))

        def diem(x):
            e, li, ze = x
            return (0 if (z is not None and ze is not None and abs(ze - z) < 0.02) else 1,
                    0 if _loai(e) == r.get("loai") else 1, li.Id.Value if li is not None else 0, e.Id.Value)
        uv.sort(key=diem)
        e, li, ze = uv[0]
        d = diem(uv[0])
        cach = u"cùng Mark" + (u"" if d[0] == 0 else u", KHÁC TẦNG duyệt (%s)" % r.get("tang")) + (
            u"" if d[1] == 0 else u", KHÁC LOẠI duyệt (nay %s)" % _loai(e))
        return (li.Id.Value * CHIA_ID if li is not None else 0) + e.Id.Value, cach


def _ten_view_ct(r):
    """Tên view mặt đứng lõi Chi tiết cửa tạo cho đối tượng (như ten_view_hop_le của lõi)."""
    import re
    s = u"%s %s - MẶT ĐỨNG" % (u"CT VÁCH KÍNH" if r.get("nhom") == u"Vách kính" else u"CT CỬA", r["mark"])
    return re.sub(u"[\\\\:{}\\[\\]|;<>?`~]", u"", s).strip()


def sheet_chi_tiet(doc, m):
    """Số hiệu các bản vẽ đang chứa chi tiết của nhóm m (theo tên view mặt đứng)."""
    ten = set(_ten_view_ct(r) for r in m["doi_tuong"])
    ra = set()
    for v in DB.FilteredElementCollector(doc).OfClass(DB.View):
        if not v.IsTemplate and v.Name in ten:
            s = so_sheet_cua(v)
            if s:
                ra.add(s)
    return sorted(ra)


def tim_vach_mark(doc, r, vach_ds):
    """1 dòng đặt Mark → (vách | None, cách). Đúng id: cùng loại, dài / cao lệch ≤ 20 mm, tâm lệch ≤ 100 mm; không thì vách
    cùng loại + dài + cao có tâm lệch ≤ 300 mm (gần nhất)."""
    import math

    def lech(w):
        if not _la_vach(w) or _loai(w) != r["loai"]:
            return None
        try:
            cv = w.Location.Curve
            bb = w.get_BoundingBox(None)
            if abs(_mm(cv.Length) - r["dai"]) > 20 or abs(_mm(bb.Max.Z - bb.Min.Z) - r["cao"]) > 20:
                return None
            g = cv.GetEndPoint(0).Add(cv.GetEndPoint(1)).Multiply(0.5)
            return math.hypot(_mm(g.X) - r["x"], _mm(g.Y) - r["y"])
        except Exception:
            return None
    w = doc.GetElement(DB.ElementId(int(r["id"])))
    d = lech(w) if w is not None else None
    if d is not None and d <= 100:
        return w, u"đúng id"
    gan = sorted((x, w_) for x, w_ in ((lech(w_), w_) for w_ in vach_ds) if x is not None and x <= 300)
    if gan:
        return gan[0][1], u"KHÁC id (id duyệt %s), cùng loại / dài / cao, tâm lệch %.0f mm" % (r["id"], gan[0][0])
    return None, u"KHÔNG THẤY vách id %s (%s %.0f × %.0f) ở (%.0f, %.0f)" % (r["id"], r["loai"], r["dai"], r["cao"], r["x"],
                                                                         r["y"])


def ke_hoach_mark(doc, ds):
    """[(dòng, vách | None, cách, việc)] việc: "dat" / "dung" / "khac" / "thieu" / "khoa" (phần tử người khác đang mượn)."""
    vach_ds = [w for w in DB.FilteredElementCollector(doc).OfClass(DB.Wall) if _la_vach(w)]
    ra = []
    for r in ds:
        w, cach = tim_vach_mark(doc, r, vach_ds)
        if w is None:
            ra.append((r, None, cach, "thieu"))
            continue
        p = w.get_Parameter(DB.BuiltInParameter.ALL_MODEL_MARK)
        cu = ((p.AsString() if p else None) or u"").strip()
        viec = "dung" if cu == r["mark"] else ("khac" if cu else "dat")
        if viec == "dat" and doc.IsWorkshared:
            try:
                if DB.WorksharingUtils.GetCheckoutStatus(doc, w.Id) == DB.CheckoutStatus.OwnedByOtherUser:
                    viec = "khoa"
            except Exception:
                pass
        ra.append((r, w, cach, viec))
    return ra


def dat_mark_vk(doc, ds, ghi):
    """Đặt Mark vách kính theo bảng đã duyệt (chỉ khi Mark trống). Trả về các dòng báo cáo."""
    kh = ke_hoach_mark(doc, ds)
    dong = []
    t = DB.Transaction(doc, u"%s – đặt Mark vách kính" % TIEU_DE)
    t.Start()
    try:
        for r, w, cach, viec in kh:
            if viec == "dat":
                try:
                    w.get_Parameter(DB.BuiltInParameter.ALL_MODEL_MARK).Set(r["mark"])
                    dong.append(u"Mark %s → vách %d (%s)" % (r["mark"], w.Id.Value, cach))
                except Exception as ex:
                    dong.append(u"LỖI đặt Mark %s cho vách %d: %s" % (r["mark"], w.Id.Value, ex))
            elif viec == "dung":
                dong.append(u"Mark %s đã có trên vách %d – giữ nguyên" % (r["mark"], w.Id.Value))
            elif viec == "khac":
                p = w.get_Parameter(DB.BuiltInParameter.ALL_MODEL_MARK)
                dong.append(u"Mark khác: vách %d đang có '%s' (duyệt '%s') – KHÔNG đổi, cần xem lại" % (
                    w.Id.Value, p.AsString(), r["mark"]))
            elif viec == "khoa":
                dong.append(u"Mark %s: vách %d đang do người khác mượn – không đặt được" % (r["mark"], w.Id.Value))
            else:
                dong.append(u"Mark %s: %s" % (r["mark"], cach))
        t.Commit()
    except BaseException:
        if t.HasStarted() and not t.HasEnded():
            t.RollBack()
        raise
    for ln in dong:
        ghi(u"   | " + ln)
    return dong


# ---------------------------------------------------------------- đọc mô hình

def mat_bang_nguon(doc, ten):
    ung = [v for v in DB.FilteredElementCollector(doc).OfClass(DB.ViewPlan)
           if not v.IsTemplate and v.Name == ten and v.GenLevel is not None]
    ung.sort(key=lambda v: 0 if v.ViewType == DB.ViewType.FloorPlan else 1)
    return ung[0] if ung else None


def _tpl_cua(doc, v):
    return doc.GetElement(v.ViewTemplateId) if v.ViewTemplateId != DB.ElementId.InvalidElementId else None


def view_dich(doc, mb, nut):
    """View đích của nút trên tầng của mặt bằng mb, tìm như lõi: Định vị + tag cửa = mặt bằng tên 'MẶT BẰNG ĐỊNH VỊ CỬA -
    <tầng>'; nút khác = mặt bằng cùng tầng có chữ khoá trong tên view / tên view template (xếp theo tên)."""
    lv = mb.GenLevel.Id.Value
    ds = []
    for v in DB.FilteredElementCollector(doc).OfClass(DB.ViewPlan):
        if v.IsTemplate or v.ViewType != DB.ViewType.FloorPlan or v.GenLevel is None or v.GenLevel.Id.Value != lv:
            continue
        if nut == "TagCua":
            if v.Name == u"%s - %s" % (NUT[nut]["ten_goc"], mb.GenLevel.Name):
                ds.append(v)
        else:
            t = _tpl_cua(doc, v)
            if NUT[nut]["tu_khoa"] in kd(v.Name) or (t is not None and NUT[nut]["tu_khoa"] in kd(_ten(t))):
                ds.append(v)
    ds.sort(key=lambda v: v.Name)
    return ds


def so_sheet_cua(view):
    try:
        p = view.get_Parameter(DB.BuiltInParameter.VIEWER_SHEET_NUMBER)
        s = p.AsString() if p is not None else None
        return s if s and s not in (u"---", u"-") else None
    except Exception:
        return None


def _sheet_trong(doc, s):
    if s.IsPlaceholder or s.GetAllPlacedViews().Count:
        return False
    return not any(not x.IsTitleblockRevisionSchedule
                   for x in DB.FilteredElementCollector(doc, s.Id).OfClass(DB.ScheduleSheetInstance))


def kiem_tra(doc, muc_ds):
    """Điền cho từng mục: duoc (chạy được), tinh_trang (chữ hiện trong bảng), canh_bao (bool)."""
    sheets = dict((s.SheetNumber, s) for s in DB.FilteredElementCollector(doc).OfClass(DB.ViewSheet))
    tpl_co = set(_ten(t) for t in arv_hoi_sheet._templates(doc))
    khung = set(u"%s : %s" % (s.FamilyName, _ten(s)) for s in DB.FilteredElementCollector(doc)
                .OfClass(DB.FamilySymbol).OfCategory(DB.BuiltInCategory.OST_TitleBlocks))
    ds_cua = None
    ten_view = None
    for m in muc_ds:
        m["duoc"], m["canh_bao"] = True, False
        if m["nut"] == "DatMarkVK":           # 2026-11-30: hồ sơ của file link
            kh = ke_hoach_mark(doc, m["vach"])
            dem = dict((k, sum(1 for x in kh if x[3] == k)) for k in ("dat", "dung", "khac", "thieu", "khoa"))
            y = [u"%d vách: đặt mới %d, đã đúng %d" % (len(kh), dem["dat"], dem["dung"])]
            if dem["khac"] or dem["thieu"] or dem["khoa"]:
                m["canh_bao"] = True
                y.append(u"LƯU Ý: Mark khác (giữ nguyên) %d, không thấy %d, người khác đang mượn %d" % (
                    dem["khac"], dem["thieu"], dem["khoa"]))
            m["duoc"] = dem["dat"] > 0
            if not m["duoc"]:
                y.append(u"không có gì để đặt")
            m["tinh_trang"] = u"; ".join(y)
            continue
        if m["nut"] == "ChiTietCua":          # 2026-11-30
            if mat_bang_nguon(doc, m["view"]) is None:
                m["duoc"], m["canh_bao"] = False, True
                m["tinh_trang"] = u"KHÔNG CHẠY: file không có mặt bằng tầng tên '%s'" % m["view"]
                continue
            if ds_cua is None:
                ds_cua = DsCua(doc)
                ten_view = set(v.Name for v in DB.FilteredElementCollector(doc).OfClass(DB.View) if not v.IsTemplate)
            thieu, khac, n_co = [], 0, 0
            for r in m["doi_tuong"]:
                ig, cach = ds_cua.tim(r)
                if ig is None:
                    thieu.append(r["mark"])
                elif cach != u"đúng đối tượng đã duyệt":
                    khac += 1
                if _ten_view_ct(r) in ten_view:
                    n_co += 1
            n = len(m["doi_tuong"])
            y = [u"tìm thấy %d / %d đối tượng%s" % (n - len(thieu), n, u" (%d theo Mark, khác id lúc duyệt)" % khac if khac
                                                      else u"")]
            if n_co:
                y.append(u"đã có chi tiết %d (không làm lại)" % n_co)
            if thieu:
                m["canh_bao"] = True
                lk = m.get("mark_link") or {}
                trong_lk = [x for x in thieu if x in (lk.get("mark") or [])]
                y.append(u"THIẾU: %s" % u", ".join(thieu))
                if trong_lk:
                    y.append(u"%d Mark vách kính chỉ có trong bản chép link đã duyệt – mở file %s bấm nút này để đặt Mark, "
                             u"Synchronize, Reload link rồi bấm lại" % (len(trong_lk), lk.get("file") or u"link"))
            if n_co == n:
                y.append(u"đã làm hết")
            m["duoc"] = n > len(thieu)
            y.append(u"cửa Fire Rating / thang máy / louver: nút tự bỏ qua như lúc duyệt")
            m["tinh_trang"] = u"; ".join(y)
            continue
        mb = mat_bang_nguon(doc, m["view"])
        if mb is None:
            m["duoc"], m["canh_bao"] = False, True
            m["tinh_trang"] = u"KHÔNG CHẠY: file không có mặt bằng tầng tên '%s'" % m["view"]
            continue
        y = []
        dich = view_dich(doc, mb, m["nut"])
        dang = so_sheet_cua(dich[0]) if dich else None
        if dang:
            y.append(u"đã nằm trên bản vẽ %s%s, chỉ bổ sung phần thiếu (view '%s')" % (
                dang, u"" if dang == m["so"] else u" (khác số duyệt %s)" % m["so"], dich[0].Name))
        else:
            y.append(u"dùng view có sẵn '%s'" % dich[0].Name if dich else u"tạo view mới")
            sh = sheets.get(m["so"])
            if sh is None:
                y.append(u"tạo bản vẽ mới %s" % m["so"])
            elif _sheet_trong(doc, sh):
                y.append(u"đặt vào bản vẽ trống có sẵn %s – %s" % (m["so"], sh.Name))
            else:
                m["canh_bao"] = True
                y.append(u"LƯU Ý: số %s đã có nội dung khác → lõi dùng số kế tiếp" % m["so"])
        if NUT[m["nut"]].get("hoi_chon") and len(dich) > 1:
            m["canh_bao"] = True
            y.append(u"LƯU Ý: tầng có %d view cùng loại → nút hỏi chọn view" % len(dich))
        if m["tpl"] and m["tpl"] not in tpl_co:
            m["canh_bao"] = True
            y.append(u"LƯU Ý: thiếu view template '%s' (giữ template đang có)" % m["tpl"])
        if m["kt"] and m["kt"] not in khung and not dang:
            m["canh_bao"] = True
            y.append(u"LƯU Ý: thiếu khung tên '%s'" % m["kt"])
        m["tinh_trang"] = u"; ".join(y)
    return muc_ds


# ---------------------------------------------------------------- bảng kiểm trước khi chạy

def hoi_ke_hoach(ch, ten_f, muc_ds, khop_ten, ghi_chu_tag=u""):
    """Bảng kiểm. Trả về (danh sách mục được tích, kiểu tag cửa "gon" / "2o" / "goc"); (None, None) = Huỷ."""
    clr.AddReference("System.Windows.Forms")
    clr.AddReference("System.Drawing")
    from System.Windows.Forms import (Form, Label, ListView, ListViewItem, ColumnHeaderStyle, Button, DialogResult,
                                      FormStartPosition, FormBorderStyle, CheckState)
    from System.Windows.Forms import View as KieuXem
    from System.Drawing import Size, Point, Font, FontStyle, Color
    f = Form()
    f.Text = TIEU_DE
    f.StartPosition = FormStartPosition.CenterScreen
    f.FormBorderStyle = FormBorderStyle.FixedDialog
    f.MaximizeBox = False
    f.MinimizeBox = False
    f.Font = Font("Segoe UI", 9.0)
    rong = 1180          # 2026-11-30: rộng hơn cho dòng chi tiết cửa (cũ 1040)
    y = 12
    lb = Label()
    lb.Text = ch.get("ten", ch["_ma"])
    lb.Font = Font(f.Font, FontStyle.Bold)
    lb.Location = Point(14, y)
    lb.Size = Size(rong - 28, 20)
    f.Controls.Add(lb)
    y += 22
    lb2 = Label()
    lb2.Text = u"File đang mở: %s%s" % (ten_f, u"" if khop_ten else u"   –   TÊN FILE KHÔNG KHỚP hồ sơ đã duyệt (%s)" % (
        u", ".join(ch.get("nhan_file", []))))
    if not khop_ten:
        lb2.ForeColor = Color.FromArgb(170, 60, 0)
    lb2.Location = Point(14, y)
    lb2.Size = Size(rong - 28, 20)
    f.Controls.Add(lb2)
    y += 26
    lv = ListView()
    lv.View = KieuXem.Details
    lv.CheckBoxes = True
    lv.FullRowSelect = True
    lv.GridLines = True
    lv.HeaderStyle = ColumnHeaderStyle.Nonclickable
    lv.Location = Point(14, y)
    cao = min(max(len(muc_ds), 6), 22) * 20 + 36
    lv.Size = Size(rong - 28, cao)
    for nhan, w in ((u"Mặt bằng", 136), (u"Việc", 236), (u"Bản vẽ duyệt", 92), (u"Tỉ lệ", 50), (u"Tình trạng trong file đang mở", rong - 28 - 136 - 236 - 92 - 50 - 6)):
        lv.Columns.Add(nhan, w)
    for m in muc_ds:
        # 2026-11-30: chi tiết cửa / Mark vách kính không theo 1 mặt bằng
        it = ListViewItem(m["view"] if m["nut"] in NUT else u"(nhiều tầng)" if m["nut"] == "ChiTietCua" else u"(file này)")
        it.SubItems.Add(nhan_nut(m["nut"]) + (u" – %s" % m["nhan"] if m.get("nhan") else u""))
        it.SubItems.Add(m["so"])
        it.SubItems.Add(u"1:%d" % m["tl"] if m["tl"] else u"")
        it.SubItems.Add(m["tinh_trang"])
        it.Checked = bool(m["duoc"])
        if not m["duoc"]:
            it.ForeColor = Color.Gray
        elif m["canh_bao"]:
            it.ForeColor = Color.FromArgb(170, 60, 0)
        lv.Items.Add(it)

    def chan(sender, e):                 # mục không chạy được thì không tích được
        if not muc_ds[e.Index]["duoc"]:
            e.NewValue = CheckState.Unchecked

    lv.ItemCheck += chan
    f.Controls.Add(lv)
    y += cao + 8
    n_duoc = sum(1 for m in muc_ds if m["duoc"])
    co_ct = any(m["nut"] == "ChiTietCua" and m["duoc"] for m in muc_ds)
    lb3 = Label()
    if all(m["nut"] == "DatMarkVK" for m in muc_ds):
        lb3.Text = (u"Bấm Chạy: đặt Mark cho các vách kính trong file đang mở đúng như bản chép đã duyệt. Chỉ đặt khi vách chưa "
                    u"có Mark; vách đang có Mark khác thì giữ nguyên và báo. Không sửa gì khác.\n"
                    u"Xong thì lưu / Synchronize file này, sang file chính Reload link rồi bấm lại nút này ở file chính.\n"
                    u"Hoàn tác: Ctrl+Z 1 lần.")
    else:
        lb3.Text = (u"Bấm Chạy: lần lượt chạy các mục đang tích bằng đúng các nút HS TKBVTC, trả lời sẵn theo phương án đã "
                    u"duyệt (không hỏi lại từng nút). Không sửa view template; mục đã làm rồi thì không vẽ trùng.\n"
                    u"Định vị cửa: vách kính tag bằng Mark; cửa đi / cửa sổ nằm trong vách kính không tag, không vào bảng thống "
                    u"kê. Không tự xoá gì: mặt bằng đã tag từ trước thì HỎI rồi mới xoá tag cửa cũ trên cửa trong vách kính / vẽ "
                    u"lại bảng thống kê cũ.\n"
                    + (u"Chi tiết cửa chạy lâu (mỗi cửa vài phút đến hơn 10 phút, cả bộ có thể nhiều giờ). " if co_ct else
                       u"Revit sẽ bận vài phút. ")
                    + u"Nên Synchronize / lưu file trước khi chạy.")
    lb3.Location = Point(14, y)
    lb3.Size = Size(rong - 28, 84)
    f.Controls.Add(lb3)
    y += 88
    # Kiểu tag cửa (chỉ khi có mục Định vị + tag cửa)
    from System.Windows.Forms import ComboBox, ComboBoxStyle, CheckBox
    cb_tag = ComboBox()
    co_tag = any(m["nut"] == "TagCua" for m in muc_ds)
    if co_tag:
        lb4 = Label()
        lb4.Text = u"Tag cửa:"
        lb4.Location = Point(14, y + 7)
        lb4.Size = Size(56, 20)
        f.Controls.Add(lb4)
        cb_tag.DropDownStyle = ComboBoxStyle.DropDownList
        kieu_ds = kieu_tag_dung()
        for _, chu in kieu_ds:
            cb_tag.Items.Add(chu)
        ma_ds = [k for k, _ in kieu_ds]
        mac_dinh = ch.get("tag_cua") if ch.get("tag_cua") in ma_ds else ("chu" if "chu" in ma_ds else "goc")
        cb_tag.SelectedIndex = ma_ds.index(mac_dinh)
        cb_tag.Location = Point(72, y + 3)
        cb_tag.Size = Size(600, 24)
        f.Controls.Add(cb_tag)
        if ghi_chu_tag:
            lb5 = Label()
            lb5.Text = ghi_chu_tag
            lb5.ForeColor = Color.FromArgb(170, 60, 0)
            lb5.Location = Point(14, y + 32)
            lb5.Size = Size(rong - 28, 20)
            f.Controls.Add(lb5)
            y += 24
        y += 34
    # 2026-11-30: lưu file sau mỗi mục (mặc định bật khi có chi tiết cửa – chạy nhiều giờ)
    ck_luu = CheckBox()
    ck_luu.Text = (u"Lưu file (Save) sau mỗi mục xong – Revit dừng giữa chừng thì mở lại file, bấm lại nút này: mục đã xong "
                   u"không làm lại. Không Synchronize.")
    ck_luu.Checked = co_ct
    ck_luu.Location = Point(14, y + 5)
    ck_luu.Size = Size(rong - 260, 22)
    if not all(m["nut"] == "DatMarkVK" for m in muc_ds):
        f.Controls.Add(ck_luu)
    ok = Button()
    ok.Text = u"Chạy"
    ok.Size = Size(100, 30)
    ok.Location = Point(rong - 228, y)
    ok.DialogResult = DialogResult.OK
    ok.Enabled = n_duoc > 0
    huy = Button()
    huy.Text = u"Huỷ"
    huy.Size = Size(100, 30)
    huy.Location = Point(rong - 118, y)
    huy.DialogResult = DialogResult.Cancel
    f.Controls.Add(ok)
    f.Controls.Add(huy)
    f.AcceptButton = ok
    f.CancelButton = huy
    f.ClientSize = Size(rong, y + 44)
    anh_thu = os.environ.get("ARV_HOI_ANH")          # chỉ khi thử: vẽ bảng ra PNG, không hiện cửa sổ, coi như bấm Chạy
    if anh_thu:
        from System.Drawing import Bitmap, Rectangle
        from System.Windows.Forms import Application
        f.StartPosition = FormStartPosition.Manual
        f.Location = Point(-5000, -5000)
        f.ShowInTaskbar = False
        f.Opacity = 0.0
        f.Show()
        Application.DoEvents()
        bm = Bitmap(f.Width, f.Height)
        f.DrawToBitmap(bm, Rectangle(0, 0, f.Width, f.Height))
        bm.Save(anh_thu)
        f.Hide()
    elif f.ShowDialog() != DialogResult.OK:
        return None, None, None
    kieu = kieu_ds[cb_tag.SelectedIndex][0] if co_tag and cb_tag.SelectedIndex >= 0 else "goc"
    luu = bool(ck_luu.Checked) and not all(m["nut"] == "DatMarkVK" for m in muc_ds)
    return [m for i, m in enumerate(muc_ds) if m["duoc"] and lv.Items[i].Checked], kieu, luu


# ---------------------------------------------------------------- trả lời sẵn hộp thoại của từng nút

def _tpl_tl(doc, view, nut, m):
    """(tên template, tỉ lệ) truyền cho lõi: phương án đã duyệt; riêng view đích đã nằm trên bản vẽ thì giữ template /
    tỉ lệ đang có (không đổi cách trình bày người dùng đã đặt lên bản vẽ)."""
    mb = mat_bang_nguon(doc, m["view"]) or view
    dich = view_dich(doc, mb, nut)
    if dich and so_sheet_cua(dich[0]):
        t = _tpl_cua(doc, dich[0])
        tl = t.Scale if t is not None and arv_hoi_sheet._tpl_khoa_tl(t) else dich[0].Scale
        return (_ten(t) if t is not None else arv_hoi_sheet.KHONG_TPL), tl
    return (m["tpl"] or u""), (m["tl"] or view.Scale)


def _tra_loi(nut):
    """Hàm thay arv_hoi_sheet.<ham>: cùng dạng kết quả {IN: giá trị} nhưng không hiện hộp thoại."""
    tt = NUT[nut]

    def ham(doc, view, *a):
        m = _DANG.get("muc")
        if m is None or m["nut"] != nut:
            return None
        tang = view.GenLevel.Name if view.GenLevel is not None else view.Name
        ten_bv = m["ten"] or u"%s %s" % (tt["ten_goc"], tang.upper())
        tpl, tl = _tpl_tl(doc, view, nut, m)
        if nut == "TagCua":             # như arv_hoi_sheet.hoi
            ra = {6: False, 21: True, 22: m["gd"], 23: m["hm"], 24: m["kho"], 25: m["kt"], 26: m["so"], 27: ten_bv}
            ra.update(_TAG_IN)          # ô nhập thêm theo kiểu tag (vd. 30: True = tag 2 ô kiểu cũ)
        else:                           # như arv_hoi_sheet._hoi_mat_bang + _doi_in
            t = _tpl_cua(doc, view)
            la_dich = tt["tu_khoa"] in kd(view.Name) or (t is not None and tt["tu_khoa"] in kd(_ten(t)))
            if la_dich and so_sheet_cua(view):
                kq = {10: True}
            else:
                kq = {10: True, 11: m["gd"], 12: m["hm"], 13: m["kho"], 14: m["kt"], 15: m["so"], 16: ten_bv.upper()}
            ra = dict((k + tt["dich"], v) for k, v in kq.items())
        ra[tt["in_tpl"]] = tpl
        ra[tt["in_tl"]] = float(tl)
        ra[tt["in_log"]] = os.path.join(thu_muc_log(), tt["log"])
        ra.update(m.get("them_in") or {})          # 2026-11-30: ô nhập thêm của mục (vd. 21 = Không dùng CAD link)
        _DANG["tra_loi"] = ra
        return ra
    return ham


def _tra_loi_ctc(doc, view, uidoc=None):
    """Thay arv_hoi_sheet.hoi_chi_tiet_cua (2026-11-30, như agent hs-tkbvtc lúc duyệt): khung tên / tên / số hiệu / giai đoạn
    / hạng mục của bản vẽ chi tiết cửa + bản vẽ vách kính riêng; IN[0] = id ghép các đối tượng đã tìm lại."""
    m = _DANG.get("muc")
    if m is None or m["nut"] != "ChiTietCua":
        return None
    ra = {1: m["kt"], 2: (m["ten"] or u"CHI TIẾT CỬA").upper(), 3: m["so"], 16: m["gd"], 17: m["hm"],
          18: m["kt"], 19: (m["ten_vk"] or u"CHI TIẾT VÁCH KÍNH").upper(), 20: m["so_vk"], 21: m["gd"], 22: m["hm"]}
    ra.update(m.get("them_in") or {})
    ra[0] = m.get("ids") or u""
    _DANG["tra_loi"] = ra
    return ra


def luu_file(doc, ghi):
    """doc.Save() (file local của central: lưu local, KHÔNG Synchronize). Lỗi thì báo, chạy tiếp."""
    try:
        doc.Save()
        ghi(u"   Đã lưu file %s" % datetime.datetime.now().strftime("%H:%M:%S"))
        return True
    except Exception as ex:
        ghi(u"   Không lưu được file: %s" % ex)
        return False


# ---------------------------------------------------------------- kết quả nhận diện CAD của lần duyệt

def chep_dem_cad(ch, ghi):
    """Chép lib\\ho_so_duyet\\<mã>\\cad\\<log nút>\\<thư mục khoá> → <log>\\<log nút>\\cad\\ nếu chưa có (không ghi đè)."""
    goc = os.path.join(THU_MUC_CAU_HINH, ch["_ma"], "cad")
    n = 0
    if not os.path.isdir(goc):
        return 0
    for ten_nut in os.listdir(goc):
        for td in glob.glob(os.path.join(goc, ten_nut, "*")):
            if not os.path.isdir(td):
                continue
            dich = os.path.join(thu_muc_log(), ten_nut, "cad", os.path.basename(td))
            if os.path.isdir(dich):
                continue
            try:
                shutil.copytree(td, dich)
                n += 1
            except Exception as ex:
                ghi(u"Không chép được kết quả nhận diện CAD %s: %s" % (os.path.basename(td), ex))
    return n


# ---------------------------------------------------------------- chạy

class _Bat(object):
    """Hứng chữ các nút in ra (để gom báo cáo)."""

    def __init__(self, ghi):
        self._ghi = ghi
        self.dong = []

    def write(self, s):
        for ln in u"{}".format(s or u"").splitlines():
            if ln.strip():
                self.dong.append(ln.rstrip())
                self._ghi(u"   | " + ln.rstrip())

    def flush(self):
        pass


class _UiDocGia(object):
    """Bỏ RequestViewChange cuối mỗi nút (yêu cầu đổi view còn treo làm nút sau chạy nhầm view)."""

    def __init__(self, u):
        self._u = u

    def __getattr__(self, n):
        return getattr(self._u, n)

    def RequestViewChange(self, v):
        pass


class _UiAppGia(object):
    def __init__(self, a):
        self._a = a

    def __getattr__(self, n):
        return getattr(self._a, n)

    @property
    def ActiveUIDocument(self):
        return _UiDocGia(self._a.ActiveUIDocument)


class _Nhom(object):
    """TransactionGroup bọc các lần chạy → gom mục Undo."""

    def __init__(self, doc, ghi):
        self._doc, self._ghi, self._tg, self.so_nhom = doc, ghi, None, 0
        self.tat = bool(os.environ.get("ARV_HO_SO_DUYET_KHONG_NHOM"))

    def mo(self, ten):
        if self.tat or self._tg is not None:
            return
        try:
            self._tg = DB.TransactionGroup(self._doc, ten)
            self._tg.Start()
            self.so_nhom += 1
        except Exception as ex:
            self._tg = None
            self.tat = True
            self._ghi(u"Không mở được TransactionGroup (%s) – chạy không gom Undo." % ex)

    def dong(self):
        if self._tg is None:
            return
        try:
            self._tg.Assimilate()
        except Exception as ex:
            self._ghi(u"Không gom được Undo: %s" % ex)
        self._tg = None


def _doi_view(uidoc, doc, v, nhom, ten_nhom):
    """Mở mặt bằng v. Đang trong TransactionGroup mà Revit không cho đổi view thì gom group, đổi view, mở group mới."""
    if doc.ActiveView is not None and doc.ActiveView.Id.Value == v.Id.Value:
        return
    try:
        uidoc.ActiveView = v
    except Exception:
        pass
    if doc.ActiveView is None or doc.ActiveView.Id.Value != v.Id.Value:
        nhom.dong()
        uidoc.ActiveView = v
        nhom.mo(ten_nhom)
    if doc.ActiveView is None or doc.ActiveView.Id.Value != v.Id.Value:
        raise Exception(u"Không mở được mặt bằng '%s' – mục này không chạy." % v.Name)


def _don_clr():
    """2026-11-30 (thử nền G19 Side, mục Ngăn cháy lan tầng 4): giữa các mục Revit có lúc nạp thêm assembly tham chiếu
    DesktopConnectorInterop 26 (máy không có) → lần clr.AddReference ĐẦU TIÊN sau đó lỗi FileNotFoundException lúc pythonnet
    quét kiểu của assembly mới, các lần sau thì qua (mục kế tiếp chạy bình thường). Gọi trước, bỏ lỗi, để script nút không vấp."""
    for _ in range(2):
        try:
            clr.AddReference("RevitAPI")
            return
        except Exception:
            pass


# 2026-11-30 (thử nền G19 Side): lõi Chi tiết cửa của Archivina tìm bản vẽ có lưới ô / khung tên bằng
# FilteredElementCollector(doc, <sheet>.Id) trên MỌI bản vẽ của model – Revit phải dựng lại hình từng bản vẽ (kể cả mọi view
# đặt trên đó, view có link nặng 40 – 70 giây / bản vẽ): journal phiên 126 dựng lại 56 bản vẽ, 36 phút trước khi làm cửa đầu
# tiên, lặp lại ở mỗi nhóm chi tiết cửa, RAM Revit lên 12 GB rồi treo. Lúc nạp lõi cho nút này (KHÔNG sửa file của
# Archivina) đổi các chỗ đó sang lọc cả model theo OwnerViewId (group lưới ô + khung tên là phần tử riêng của bản vẽ → cùng
# kết quả, không phải dựng hình). Giữ nguyên số dòng. Lõi đổi, không thấy mẫu nào thì chạy lõi gốc và ghi log.
_RE_NHOM_SHEET = re.compile(r"FilteredElementCollector\(doc, (\w+)\.Id\)\.OfClass\(Group\)")
_RE_KHUNG_SHEET = re.compile(r"FilteredElementCollector\(doc, (\w+)\.Id\)\.OfCategory\(BuiltInCategory\.OST_TitleBlocks\)"
                             r"(\s*\\?\s*)\.WhereElementIsNotElementType\(\)")


def va_loi_ctc(src):
    """Mã nguồn lõi Chi tiết cửa → (mã đã vá, số chỗ vá)."""
    src, n1 = _RE_NHOM_SHEET.subn(
        lambda m: u"[_g_ for _g_ in FilteredElementCollector(doc).OfClass(Group) if _g_.OwnerViewId.Value == %s.Id.Value]"
        % m.group(1), src)
    src, n2 = _RE_KHUNG_SHEET.subn(
        lambda m: u"[_t_ for _t_ in FilteredElementCollector(doc).OfCategory(BuiltInCategory.OST_TitleBlocks)%s"
        u".WhereElementIsNotElementType() if _t_.OwnerViewId.Value == %s.Id.Value]" % (m.group(2), m.group(1)), src)
    return src, n1 + n2


def _va_nap_loi(panel_dir, nut, ghi):
    """Nút Chi tiết cửa: thay tạm arv_dynamo_host.load_core (Archivina) bằng bản nạp có vá. Trả về hàm trả lại như cũ."""
    if nut != "ChiTietCua":
        return lambda: None
    lib = os.path.normpath(os.path.join(panel_dir, "..", "..", "lib"))
    if lib not in sys.path:
        sys.path.insert(0, lib)
    try:
        import arv_dynamo_host as h_
    except Exception as ex:
        ghi(u"   (Không nạp được arv_dynamo_host để vá lõi Chi tiết cửa: %s – chạy lõi gốc)" % ex)
        return lambda: None
    goc = h_.load_core

    def nap(core_path):
        src = goc(core_path)
        moi, n = va_loi_ctc(src)
        ghi(u"   Nạp lõi Chi tiết cửa có vá: %d chỗ tìm bản vẽ theo OwnerViewId (không dựng lại hình mọi bản vẽ)%s." % (
            n, u"" if n else u" – KHÔNG thấy mẫu cần vá (lõi đã đổi), chạy lõi gốc"))
        return moi if n else src
    h_.load_core = nap

    def tra_lai():
        h_.load_core = goc
    return tra_lai


def _chay_nut(uiapp, panel_dir, nut, ghi):
    sp = os.path.join(panel_dir, nut + ".pushbutton", "script.py")
    bat = _Bat(ghi)
    if not os.path.isfile(sp):
        bat.write(u"LỖI: không thấy nút %s (%s)" % (nut, sp))
        return bat.dong
    with io.open(sp, encoding="utf-8") as f_:
        ma = f_.read()
    cu = sys.stdout
    sys.stdout = bat
    tra_lai_loi = _va_nap_loi(panel_dir, nut, ghi)
    try:
        for lan in (1, 2):
            _don_clr()
            n_truoc = len(bat.dong)
            try:
                exec(compile(ma, sp, "exec"), {"__revit__": _UiAppGia(uiapp), "__file__": sp, "__name__": "__main__"})
                break
            except BaseException:
                tb = traceback.format_exc()
                # hỏng ngay ở bước nạp thư viện (chưa in gì, chưa sửa mô hình) vì DesktopConnectorInterop → chạy lại 1 lần
                if lan == 1 and len(bat.dong) == n_truoc and u"DesktopConnectorInterop" in tb and u"AddReference" in tb:
                    bat.write(u"(Nạp thư viện lỗi DesktopConnectorInterop lúc bắt đầu nút %s – chưa sửa gì, chạy lại 1 lần)" % nut)
                    continue
                bat.write(u"LỖI: " + tb)
                break
    finally:
        sys.stdout = cu
        tra_lai_loi()
    return bat.dong


def _thay_loi_tag(kieu_tag, ghi):
    """Đặt kiểu tag cho nút Định vị + tag cửa của Archivina. Từ 2026-11-14 MỌI kiểu chạy đúng core.py của nút đó (lõi
    riêng LOI_TAG_RIENG không còn được nạp vì chưa có phần vách kính); kiểu tag chỉ là biến môi trường / ô nhập lõi đó
    đọc: "mau" = tên family + thư mục .rfa của extension này, "chu" / "gon" = ARV_TAG_GON, "2o" = IN[30] (tag 2 ô kiểu
    cũ), "goc" = mặc định của Archivina. Không sửa file nào của Archivina. Trả về hàm trả lại như cũ."""
    ten_env = ("ARV_TAG_GON",) + ENV_TAG_MAU
    cu_env = dict((k, os.environ.get(k)) for k in ten_env)
    for k in ten_env:
        os.environ.pop(k, None)
    _TAG_IN.clear()
    if kieu_tag in ENV_TAG:
        os.environ["ARV_TAG_GON"] = ENV_TAG[kieu_tag]
    elif kieu_tag == "2o":
        _TAG_IN[30] = True
    elif kieu_tag == "mau" and co_tag_mau():    # family tag người dùng cấp: lõi đọc 3 biến này
        os.environ["ARV_TAG_FAM_CUA_DI"] = TAG_MAU["cua_di"]
        os.environ["ARV_TAG_FAM_CUA_SO"] = TAG_MAU["cua_so"]
        os.environ["ARV_TAG_FAM_THU_MUC"] = THU_MUC_TAG_RIENG
    ghi(u"Tag cửa: kiểu '%s' – lõi của nút Định vị + tag cửa (Archivina): vách kính tag bằng Mark, cửa nằm trong vách kính "
        u"không tag, không thống kê." % kieu_tag)

    def tra_lai():
        _TAG_IN.clear()
        for k, v in cu_env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
    return tra_lai


def chay(uiapp, panel_dir):
    """panel_dir: thư mục HoSo.panel của ARVTools.extension (chứa các nút <Tên>.pushbutton được chạy)."""
    uidoc = uiapp.ActiveUIDocument
    if uidoc is None:
        UI.TaskDialog.Show(TIEU_DE, u"Chưa mở dự án nào.")
        return
    doc = uidoc.Document
    if doc.IsFamilyDocument:
        UI.TaskDialog.Show(TIEU_DE, u"Đang mở family. Mở file dự án rồi bấm lại.")
        return
    ds = doc_cau_hinh()
    if not ds:
        UI.TaskDialog.Show(TIEU_DE, u"Chưa có hồ sơ đã duyệt nào (thư mục %s trống)." % THU_MUC_CAU_HINH)
        return
    ung = [d for _, d in ds if khop(doc, d)]
    khop_ten = bool(ung)
    if not ung:
        if len(ds) > 1:
            UI.TaskDialog.Show(TIEU_DE, u"File đang mở '%s' không khớp hồ sơ đã duyệt nào:\n\n%s" % (
                ten_file(doc), u"\n".join(u"- %s (file tên có: %s)" % (d.get("ten", d["_ma"]), u", ".join(
                    d.get("nhan_file", []))) for _, d in ds)))
            return
        ung = [ds[0][1]]            # chỉ có 1 hồ sơ: vẫn hiện bảng kiểm, ghi rõ tên file không khớp
    ch = ung[0]
    muc_ds = kiem_tra(doc, cac_muc(ch))
    ghi_chu_tag = u""
    try:
        if any(s.FamilyName in (u"AV_Door Tag", u"AV_Window Tag") for s in DB.FilteredElementCollector(doc).OfClass(DB.FamilySymbol)
               if s.Category is not None and s.Category.Id.Value in (int(DB.BuiltInCategory.OST_DoorTags),
                                                                    int(DB.BuiltInCategory.OST_WindowTags))):
            ghi_chu_tag = (u"File đã có family tag AV_Door / AV_Window Tag: kiểu 'chỉ chữ' / 'khung 1 ô' giữ khung đang có; "
                           u"kiểu AV-Tag-DOOR đổi tag cũ sang family mới.")
    except Exception:
        pass
    chon, kieu_tag, luu_moi = hoi_ke_hoach(ch, ten_file(doc), muc_ds, khop_ten, ghi_chu_tag)
    if os.environ.get("ARV_HOI_ANH"):          # chỉ khi thử nền
        if os.environ.get("ARV_HO_SO_DUYET_TAG"):
            kieu_tag = os.environ["ARV_HO_SO_DUYET_TAG"]
        if os.environ.get("ARV_HO_SO_DUYET_LUU") in ("0", "1"):
            luu_moi = os.environ["ARV_HO_SO_DUYET_LUU"] == "1"
        if os.environ.get("ARV_HO_SO_DUYET_CHI") and chon:
            chi = set(os.environ["ARV_HO_SO_DUYET_CHI"].split(";"))
            chon = [m for m in chon if u"%s|%s" % (m["view"], m["nut"]) in chi]
    if not chon:
        return

    t0 = datetime.datetime.now()
    td_log = os.path.join(thu_muc_log(), "ho_so_duyet")
    if not os.path.isdir(td_log):
        os.makedirs(td_log)
    duong_log = os.path.join(td_log, "ho_so_duyet_%s.txt" % t0.strftime("%Y%m%d_%H%M%S"))
    flog = io.open(duong_log, "w", encoding="utf-8")

    def ghi(s):
        flog.write(u"{}\n".format(s))
        flog.flush()

    ghi(u"%s – %s" % (TIEU_DE, ch.get("ten", ch["_ma"])))
    ghi(u"File: %s | bắt đầu %s | %d mục | lưu file sau mỗi mục: %s" % (
        doc.PathName or doc.Title, t0.strftime("%Y-%m-%d %H:%M:%S"), len(chon), u"có" if luu_moi else u"không"))
    n_dem = chep_dem_cad(ch, ghi)
    if n_dem:
        ghi(u"Chép %d kết quả nhận diện CAD của lần duyệt vào thư mục đệm (DWG / script đã đổi thì lõi tự nhận diện lại)." % n_dem)
    tra_loi_tag = _thay_loi_tag(kieu_tag, ghi)
    av_goc = doc.ActiveView
    goc = dict((NUT[n]["ham"], getattr(arv_hoi_sheet, NUT[n]["ham"])) for n in NUT)
    goc["hoi_chi_tiet_cua"] = arv_hoi_sheet.hoi_chi_tiet_cua
    for n in NUT:
        setattr(arv_hoi_sheet, NUT[n]["ham"], _tra_loi(n))
    arv_hoi_sheet.hoi_chi_tiet_cua = _tra_loi_ctc
    nhom = _Nhom(doc, ghi)
    ket_qua = []
    ds_cua = None
    try:
        if not luu_moi:
            nhom.mo(TIEU_DE)
        for m in chon:
            kq = {"muc": m, "dong": [], "sheet": None, "loi": False}
            ket_qua.append(kq)
            ghi(u"=== %s – %s (%s) %s" % (m["view"] or m.get("nhan") or u"-", nhan_nut(m["nut"]) + (
                u" – %s" % m["nhan"] if m.get("nhan") and m["nut"] in NUT_THEM else u""), m["so"],
                datetime.datetime.now().strftime("%H:%M:%S")))
            if luu_moi:                  # mỗi mục 1 nhóm Undo, xong thì lưu
                nhom.mo(u"%s – %s %s" % (TIEU_DE, nhan_nut(m["nut"]), m["view"] or m.get("nhan") or u""))
            try:
                if m["nut"] == "DatMarkVK":
                    kq["dong"] = dat_mark_vk(doc, m["vach"], ghi)
                else:
                    mb = mat_bang_nguon(doc, m["view"])
                    if mb is None:
                        raise Exception(u"File không có mặt bằng tầng tên '%s'" % m["view"])
                    _doi_view(uidoc, doc, mb, nhom, TIEU_DE)
                    _DANG.clear()
                    _DANG["muc"] = m
                    dong_tim = []
                    if m["nut"] == "ChiTietCua":
                        if ds_cua is None:
                            ds_cua = DsCua(doc)
                        ids, thieu = [], []
                        for r in m["doi_tuong"]:
                            ig, cach = ds_cua.tim(r)
                            dong_tim.append(u"Đối tượng: %s (%s, %s) → %s" % (r["mark"], r.get("nhom"), r.get("tang"),
                                                                           u"id %s, %s" % (ig, cach) if ig else cach))
                            if ig:
                                ids.append(u"%d" % ig)
                            else:
                                thieu.append(r["mark"])
                        for ln in dong_tim:
                            ghi(u"   | " + ln)
                        if thieu:
                            dong_tim.append(u"KHÔNG THẤY %d đối tượng: %s" % (len(thieu), u", ".join(thieu)))
                        if not ids:
                            raise Exception(u"Không tìm thấy đối tượng nào của nhóm – không chạy nút Chi tiết cửa.")
                        m["ids"] = u";".join(ids)
                        try:                 # lõi lấy IN[0]; bỏ vùng chọn đang có cho chắc
                            from System.Collections.Generic import List as _Ds
                            uidoc.Selection.SetElementIds(_Ds[DB.ElementId]())
                        except Exception:
                            pass
                    kq["dong"] = dong_tim + _chay_nut(uiapp, panel_dir, m["nut"], ghi)
                    if _DANG.get("tra_loi") is not None:
                        ghi(u"   trả lời hộp thoại: %s" % _DANG["tra_loi"])
                    if m["nut"] == "ChiTietCua":
                        kq["sheet"] = u", ".join(sheet_chi_tiet(doc, m)) or None
                    else:
                        dich = view_dich(doc, mb, m["nut"])
                        kq["sheet"] = so_sheet_cua(dich[0]) if dich else None
                        kq["view"] = dich[0].Name if dich else None
            except BaseException:
                kq["dong"].append(u"LỖI: " + traceback.format_exc())
                ghi(u"   LỖI: " + traceback.format_exc())
            kq["loi"] = any(ln.strip().startswith((u"LỖI", u"Traceback")) for ln in kq["dong"])
            if luu_moi:
                nhom.dong()
                kq["luu"] = luu_file(doc, ghi)
                kq["dong"].append(u"Đã lưu file" if kq["luu"] else u"Không lưu được file (xem log)")
    finally:
        _DANG.clear()
        for k, v in goc.items():
            setattr(arv_hoi_sheet, k, v)
        tra_loi_tag()
        nhom.dong()
    try:
        if av_goc is not None and doc.ActiveView.Id.Value != av_goc.Id.Value:
            uidoc.ActiveView = av_goc
    except Exception:
        pass

    # ---- báo cáo
    giay = (datetime.datetime.now() - t0).total_seconds()
    n_loi = sum(1 for k in ket_qua if k["loi"])
    n_sheet = sum(1 for k in ket_qua if k["sheet"])
    dong = [u"%s – %s" % (TIEU_DE, ch.get("ten", ch["_ma"])),
            u"File: %s" % (doc.PathName or doc.Title),
            u"Xong %d mục trong %d giờ %02d phút: %d mục đã nằm trên bản vẽ, %d mục có LỖI." % (
                len(ket_qua), int(giay) // 3600, (int(giay) % 3600) // 60, n_sheet, n_loi),
            (u"Đã lưu file sau mỗi mục (%d / %d lần lưu được). Hoàn tác: mỗi mục 1 nhóm Undo '%s – …'. Chưa Synchronize." % (
                sum(1 for k in ket_qua if k.get("luu")), len(ket_qua), TIEU_DE) if luu_moi else
             u"Hoàn tác: Ctrl+Z %s. Chưa lưu file – xem xong rồi tự lưu / Synchronize." % (
                 u"%d lần (mỗi lần 1 nhóm '%s')" % (nhom.so_nhom, TIEU_DE) if nhom.so_nhom else u"từng bước của từng nút")),
            u"Log đầy đủ: %s" % duong_log, u"-" * 100]
    for k in ket_qua:
        m = k["muc"]
        if m["nut"] == "DatMarkVK":
            sau = u"đặt Mark %d vách" % sum(1 for ln in k["dong"] if ln.startswith(u"Mark ") and u" → vách " in ln)
        else:
            sau = u"bản vẽ %s" % k["sheet"] if k["sheet"] else u"CHƯA nằm trên bản vẽ"
        dong.append(u"%-12s | %-24s | %s%s" % (m["view"] or u"-", nhan_nut(m["nut"]) + (
            u" – %s" % m["nhan"] if m.get("nhan") and m["nut"] in NUT_THEM else u""), sau,
            u"  (view '%s')" % k["view"] if k.get("view") else u""))
        for ln in k["dong"]:
            s = ln.strip()
            if s.startswith(DONG_CHINH):
                dong.append(u"      " + s[:400])
    for ln in dong:
        ghi(ln)
    flog.close()
    try:
        from pyrevit import script
        out = script.get_output()
        out.set_title(TIEU_DE)
    except Exception:
        pass
    for ln in dong:
        print(ln)
    return ket_qua
