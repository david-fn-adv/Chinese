# -*- coding: utf-8 -*-
"""Âm Hán Việt bổ sung cho từ vựng tin tức — ngoài 1.266 chữ của build/hanviet.py.

Mỗi mục: chữ:âm, cách nhau bằng khoảng trắng. Chỉ thêm chữ THẬT SỰ xuất hiện
trong bài; không đoán, không thêm hàng loạt. Cổng kiểm tra chặn nếu thiếu.
"""

CHARS_EXT = """
布:bố 析:tích 翼:dực 据:cứ 算:toán 模:mô 投:đầu 智:trí 务:vụ 增:tăng 缓:hoãn
涨:trướng 峰:phong 谷:cốc 按:án 贷:thải 良:lương 页:hiệt 默:mặc
融:dung 估:cổ 股:cổ 芯:tâm 额:ngạch
募:mộ 截:tiệt 者:giả 券:khoán 江:giang 丰:phong 旭:húc 创:sáng
抵:để 押:áp 耗:hao 评:bình 央:ương 显:hiển
董:đổng 损:tổn
纺:phưởng 织:chức 账:trướng 币:tệ 登:đăng 浙:chiết 州:châu 县:huyện 确:xác
汇:hối 允:doãn 潘:phan 坛:đàn
降:giáng 判:phán
软:nhuyễn 盘:bàn 醒:tỉnh
宣:tuyên 审:thẩm 批:phê 效:hiệu 泄:tiết 露:lộ 监:giám 储:trữ 晓:hiểu
临:lâm 标:tiêu
惠:huệ 衡:hành 乘:thừa 采:thái
盈:doanh 披:phi 幅:phúc
扩:khuếch 缩:súc
供:cung 旦:đán 链:liên 巨:cự 徽:huy 豪:hào 杨:dương 蓉:dung 瑜:du 朱:chu 炯:quýnh
构:cấu 锁:tỏa 唯:duy 伟:vĩ
呆:ngai 浦:phố 曹:tào 频:tần 兽:thú 络:lạc
驾:giá 驶:sử 测:trắc 矿:khoáng 葛:cát 辰:thần 韬:thao 弘:hoằng 毅:nghị 苹:bình 疆:cương 蒙:mông 氪:khắc
债:trái 涛:đào
峡:hiệp 杰:kiệt
仓:thương 库:khố 案:án 赔:bồi 忧:ưu
承:thừa 诺:nặc 措:thố 施:thi
略:lược 钩:câu 璞:phác
谓:vị 鲲:côn 鹏:bằng
恶:ác 冲:xung 击:kích
罚:phạt 逾:du 协:hiệp 违:vi 揽:lãm
优:ưu 双:song 淘:đào 苏:tô 武:vũ 泽:trạch
钢:cương 阶:giai 启:khải
航:hàng 宇:vũ 射:xạ 箭:tiễn 颗:khỏa
项:hạng 限:hạn 固:cố 浮:phù
欠:khiếm 控:khống 蓬:bồng 督:đốc
简:giản 称:xưng 型:hình 领:lĩnh 域:vực 键:kiện 例:lệ 轩:hiên
聪:thông 曲:khúc 赫:hách
米:mễ 荣:vinh 耀:diệu
突:đột 训:huấn 群:quần 副:phó 缆:lãm
槛:hạm 递:đệ 渠:cừ 阿:a 维:duy 塔:tháp 辉:huy
拨:bát 覆:phúc 席:tịch 淼:miểu
归:quy 镑:bảng
册:sách 未:vị 补:bổ 扎:trát 藏:tàng 紫:tử 宸:thần
逆:nghịch 执:chấp
码:mã 延:diên 毫:hào 秒:miểu 梯:thê 署:thự 昇:thăng 腾:đằng 贝:bối 壳:xác
柴:sài 互:hỗ
伙:hỏa 抢:thưởng
混:hỗn 导:đạo 盟:minh 纳:nạp 冯:phùng 琳:lâm 宏:hoằng
闫:diêm 俊:tuấn 鸿:hồng 徐:từ
售:thụ
编:biên 割:cát 捆:khổn 属:thuộc 铜:đồng
障:chướng 剥:bác 芽:nha 闪:thiểm 郭:quách
援:viện 培:bồi 秘:bí
置:trí 剩:thặng 官:quan 旬:tuần
仍:nhưng 档:đáng 趋:xu
召:triệu 械:giới 拖:tha 粮:lương 委:ủy 栅:sách 洁:khiết 鲁:lỗ 鼎:đỉnh 镁:mỹ 伽:già 彬:bân
杭:hàng 薛:tiết 洪:hồng
壤:nhưỡng
与:dữ
"""

# Từ ghép có âm khác cách ghép từng chữ
WORD_EXT = {
    '行业': 'hàng nghiệp',      # 行 = ngành nghề đọc "hàng" (háng), không phải "hành"
    '增长': 'tăng trưởng',      # 長 ở đây đọc "trưởng", không phải "trường"
    '央行': 'ương hàng',        # 行 = ngân hàng đọc "hàng", không phải "hành"
    '行长': 'hàng trưởng',      # 行 = ngân hàng, 長 = người đứng đầu
    '支行': 'chi hàng',         # 行 = ngân hàng
    '分行': 'phân hàng',        # 行 = ngân hàng
    '参与': 'tham dự',
    '交易额': 'giao dịch ngạch', # 易 trong 交易 đọc "dịch", không phải "dị"
    '交易所': 'giao dịch sở',   # 易 trong 交易 đọc "dịch", không phải "dị"
    '相机': 'tướng cơ',         # 相 (xiàng) = hình chụp, đọc "tướng" như 照相 chiếu tướng
    '底价': 'để giá',           # 底 = đáy, đọc "để"
    '院长': 'viện trưởng',      # 長 = người đứng đầu, đọc "trưởng"
    '重组': 'trùng tổ',         # 重 (chóng) = lại, đọc "trùng"
    '西藏': 'tây tạng',         # 藏 (zàng) trong địa danh đọc "tạng", không phải "tàng"
    '推理': 'suy lý',           # 推 trong 推理 đọc "suy" (suy luận), không phải "thôi"
    '重新': 'trùng tân',        # 重 (chóng) = lại, đọc "trùng"
    '创办': 'sáng biện',        # 办 (辦) đọc "biện" như 办法 biện pháp
    '部长': 'bộ trưởng',        # 長 = người đứng đầu, đọc "trưởng"
    '秘书长': 'bí thư trưởng',  # 長 = người đứng đầu, đọc "trưởng"
    '省长': 'tỉnh trưởng',      # 長 = người đứng đầu, đọc "trưởng"
    '厅长': 'thính trưởng',     # 長 = người đứng đầu, đọc "trưởng"
    '诊断': 'chẩn đoán',        # 断 trong 诊断 đọc "đoán" (phán đoán), không phải "đoạn"
    '母行': 'mẫu hàng',         # 行 = ngân hàng, đọc "hàng"
    '村镇银行': 'thôn trấn ngân hàng', # 行 = ngân hàng, đọc "hàng"
    '用处': 'dụng xứ',          # 处 = chỗ, chốn, đọc "xứ"          # 与 trong 参与 đọc "dự" (thanh 4), không phải "dữ"
}
