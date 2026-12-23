---
title: Các quan niệm sai
source: content/E3-optics/04-instruments/08-opi-misconceptions.md
source_hash: "5bf594cc"
translator: agent
reviewed_by: ""
---

Có sáu ý sai thường gặp về mắt và các dụng cụ quang học. Mỗi ý dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:opi-telescope-bigger (Kính thiên văn làm vật to ra)
Kính thiên văn không thể thay đổi kích thước của hành tinh hay bức tường. Nó thay đổi góc mà các chùm tia đi tới mắt, theo tỉ lệ $f_\mathrm{o}/f_\mathrm{e}$ (@sec:opi-telescope). Vật trông lớn hơn vì nó chiếm góc lớn hơn, như thể nó ở gần hơn. Ở bài thực hành của @sec:opi-telescope-lab, các viên gạch trông cao gấp bốn lần. Nhưng chúng chỉ trông như khi nhìn từ một phần tư khoảng cách. Ngôi sao ở xa tới mức kích thước góc vẫn quá nhỏ để thấy, ngay cả qua kính thiên văn. Vì vậy ngôi sao vẫn là một điểm trong mọi kính thiên văn, và chỉ đĩa Airy ở @sec:opi-resolution cho nó một kích thước.
:::

::: misconception mis:opi-more-magnification (Số bội giác càng lớn càng thấy nhiều chi tiết)
Số bội giác chỉ phóng to ảnh do vật kính tạo ra. Ảnh đó đã bị nhòe do nhiễu xạ ở lỗ chắn (@sec:opi-resolution). Vật kính dầu với $\mathrm{NA} = 1{,}25$ cho thấy các điểm cách nhau \qty{0.27}{\micro m} và không gần hơn, dù dùng thị kính nào. Vượt quá khoảng 1000 lần khẩu độ số, ảnh chỉ lớn lên. Vết nhòe lớn theo, và không có chi tiết mới nào hiện ra. Kính thiên văn cũng vậy: trên vài trăm lần, thị kính chỉ phóng to vết nhòe do vật kính và do không khí.
:::

::: misconception mis:opi-brain-turns (Mắt thấy ảnh lộn ngược, và não lật nó lại)
Ảnh trên màng lưới bị lộn ngược (@sec:opi-eye), nhưng không ai nhìn vào ảnh đó. Các tế bào màng lưới gửi tín hiệu, và não gắn mỗi tế bào với một hướng trong thế giới. Tế bào ở phần dưới màng lưới luôn báo ánh sáng đến từ phía trên, nên não chẳng có gì để lật. Bức hình mà não phải lật chỉ có trong hình vẽ con mắt. Thế giới qua kính thiên văn ở @sec:opi-telescope-lab quả thật trông lộn ngược. Lý do là ở đó ảnh trên màng lưới ngược chiều so với thường lệ.
:::

::: misconception mis:opi-small-f-number (Số f nhỏ nghĩa là khẩu độ nhỏ)
Số f là tiêu cự chia cho đường kính đồng tử vào, $N = f/D$ (@sec:opi-camera). $N$ nhỏ nghĩa là $D$ lớn. Với $f = \qty{50}{mm}$, f/1,4 là lỗ mở rộng \qty{36}{mm}, còn f/16 là lỗ mở chỉ rộng \qty{3.1}{mm} (@fig:opi-f-stops). Vậy f/1,4 cho vào nhiều ánh sáng hơn 128 lần. Kí hiệu f/$N$ là một công thức: tiêu cự chia cho $N$, cho ta đường kính.
:::

::: misconception mis:opi-glasses-magnify (Kính cận làm vật to ra)
Kính cho người cận thị là thấu kính phân kì (@sec:opi-eye). Thấu kính phân kì đặt trước mắt làm ảnh trên màng lưới nhỏ đi một chút, chứ không lớn hơn. Với thấu kính $-2{,}05\ \mathrm{D}$ cách mắt \qty{12}{mm}, ảnh co lại theo hệ số $1/(1 + 0{,}012 \times 2{,}05) = 0{,}976$, khoảng 2 phần trăm. Qua kính, thế giới trông nhỏ đi một chút. Hãy nhìn khuôn mặt người đeo kính cận nặng: đôi mắt sau tròng kính trông nhỏ hơn. Kính cho người viễn thị là thấu kính hội tụ, và chúng làm đôi mắt phía sau trông lớn hơn.
:::

::: misconception mis:opi-pixels (Số điểm ảnh quyết định độ nét của camera điện thoại)
Ống kính làm nhòe mọi điểm của cảnh thành đĩa Airy bán kính $1{,}22\,\lambda N$, khoảng \qty{1.2}{\micro m} ở f/1,8 (@sec:opi-resolution). Các điểm ảnh cách nhau \qty{0.7}{\micro m}, khoảng nửa bán kính đĩa, lấy mẫu đĩa này tốt. Điểm ảnh nhỏ hơn nữa lấy mẫu cùng vết nhòe mịn hơn. Nhưng chúng không thể cho thấy chi tiết mà ống kính chưa từng cho qua. Điểm ảnh nhỏ còn thu ít ánh sáng hơn, nên nhiễu nhiều hơn. Độ nét của ảnh chụp bằng điện thoại phụ thuộc đồng thời vào ống kính, điểm ảnh, sự rung tay và khâu xử lý.
:::
