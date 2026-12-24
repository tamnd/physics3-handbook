---
title: Thiên hà và định luật Hubble
source: content/A1-astronomy/11-galaxies-and-hubble-law/index.md
source_hash: "c3498bb7"
translator: agent:m1ch12
reviewed_by: ""
---

::: figure fig:hub-opening {fig=a1-11-opening width=1}
Trường Sâu Đầu Tiên của Webb: đám thiên hà SMACS 0723 trong ánh sáng hồng ngoại gần, chụp bằng Kính viễn vọng Không gian James Webb, công bố ngày 12 tháng 7 năm 2022 [@esawebb2022smacs]. Bên trái là toàn bộ bức ảnh, rộng chừng 2,3′, vẽ ở dạng âm bản để chỗ sáng hiện thành chỗ tối. Bên phải là ô nhỏ của ảnh trái, phóng to. Gần như mọi đốm đều là một thiên hà. Điểm có sáu tia là một ngôi sao trong Ngân Hà, gần hơn rất nhiều. Vòng tròn đánh dấu thiên hà 4590, có dịch chuyển đỏ $z = 8{,}498$ [@carnall2023]. Nguồn ảnh: NASA, ESA, CSA và STScI (CC BY 4.0). Ảnh được chuyển sang xám, lấy trung bình theo khối 16 x 16 điểm ảnh (2 x 2 ở ảnh phóng to) và vẽ ở dạng âm bản.
:::

@fig:hub-opening phủ một mảng trời rộng chừng 2,3′, cỡ bằng một hạt cát cầm ở tầm tay. Thế mà nó chứa hàng nghìn đốm, và gần như mỗi đốm là một thiên hà gồm nhiều ngôi sao [@esawebb2022smacs]. Vệt mờ nhỏ trong vòng tròn là thiên hà 4590. Ánh sáng từ nó đến nơi đã bị kéo dãn $1 + z = 9{,}5$ lần (@eq:spc-redshift), và Chương 12 cho thấy độ dãn ấy nói gì về tuổi của thiên hà. Đám thiên hà phía trước bẻ cong ánh sáng ấy và làm thiên hà trông sáng gấp mười lần [@carnall2023].

Một trăm năm trước, không ai biết những thiên hà như thế tồn tại. Năm 1920, các nhà thiên văn tranh luận xem các đám mây xoắn mờ trên trời nằm trong Ngân Hà hay ở rất xa bên ngoài. Câu trả lời đến từ một loại sao có ánh sáng tăng giảm theo một nhịp đều. Chu kì của sao cho biết độ trưng, và độ trưng cùng thông lượng cho biết khoảng cách.

Chương này lần theo sợi chỉ ấy. @sec:hub-nebulae kể các tinh vân xoắn ốc đã trở thành thiên hà như thế nào, và cách bạn tự nhìn thấy thiên hà lớn gần nhất bằng mắt thường. @sec:hub-cepheids tìm định luật của các sao đập nhịp trong dữ liệu năm 1912 của Leavitt và cố định thang đo của nó bằng Gaia. @sec:hub-galaxies xếp các thiên hà theo hình dạng và vẽ bản đồ các láng giềng của ta. @sec:hub-hubble-law phát hiện rằng các thiên hà ra xa nhau, trong dữ liệu năm 1929 của Hubble và trong dữ liệu hiện đại. @sec:hub-distance-ladder leo lên thang khoảng cách và gặp hai giá trị của hằng số Hubble. Trong @sec:hub-sdss-lab, bạn đo hằng số từ quang phổ SDSS, và @sec:hub-misconceptions làm rõ vài hình dung sai.

## Mục tiêu

Sau chương này, bạn có thể:

- kể câu chuyện về Cuộc Tranh luận Lớn năm 1920, và giải thích các sao Cepheid của Hubble trong Andromeda đã kết thúc nó như thế nào;
- tìm định luật chu kì-độ trưng trong dữ liệu năm 1912 của Leavitt, và dùng nó để đo khoảng cách đến một thiên hà;
- giải thích vì sao một sao Cepheid đập nhịp với chu kì do khối lượng riêng trung bình quyết định, và các thị sai cố định điểm không của định luật như thế nào;
- xếp các thiên hà vào các lớp của Hubble, và gọi tên Nhóm Địa phương, các đám thiên hà và mạng lưới vũ trụ;
- khớp định luật Hubble với dữ liệu năm 1929 của Hubble và với dữ liệu hiện đại, và tìm thời gian Hubble;
- giải thích vì sao mọi thiên hà đều thấy cùng định luật, nên định luật không đánh dấu tâm nào;
- đo dịch chuyển đỏ của các thiên hà từ quang phổ, và tìm hằng số Hubble cùng độ bất định;
- giải thích chiếc thang khoảng cách từ thị sai đến siêu tân tinh, và vì sao hai phương pháp cho hai giá trị của hằng số Hubble.

## Bạn đã sẵn sàng chưa?

Chương này dùng thang cấp sao, môđun khoảng cách, thị sai và công thức góc nhỏ, cùng lôgarit cơ số 10. Hãy thử các câu hỏi. Nếu trả lời sai, hãy đọc lại chỗ được ghi sau câu hỏi.

::: check chk:hub-ready
1. Sao P có cấp sao 3,0 và sao Q có cấp sao 8,0. Ta nhận từ P thông lượng nhiều hơn bao nhiêu lần? (@eq:tel-flux-ratio)
2. Một ngôi sao có $m = 10{,}0$ và $M = -5{,}0$, không có bụi. Sao ở cách bao xa? (@eq:dst-distance-modulus)
3. Một ngôi sao có thị sai 0,5 mili giây cung. Sao ở cách bao nhiêu parsec? (@eq:dst-parallax)
4. Sao A có độ trưng gấp 100 lần sao B. Cấp sao tuyệt đối của chúng chênh nhau bao nhiêu? (@sec:tel-magnitudes)
5. Một đám mây rộng $\qty{10}{pc}$ nằm ở cách $\qty{1000}{pc}$. Nó trải trên một góc bao nhiêu độ? (@eq:dst-small-angle)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Vật xa nhất mà bạn nhìn thấy được không cần kính thiên văn là gì, và nó ở cách bao xa? Một ngôi sao đập nhịp trong 3 ngày và một sao khác trong 30 ngày, trong cùng một đám sao ở xa. Sao nào trông sáng hơn? Loại thiên hà nào phổ biến nhất quanh ta: các thiên hà xoắn ốc lớn như Ngân Hà, hay các thiên hà nhỏ và mờ? @sec:hub-nebulae trả lời câu hỏi đầu tiên, @sec:hub-cepheids câu thứ hai và @sec:hub-galaxies câu thứ ba.
