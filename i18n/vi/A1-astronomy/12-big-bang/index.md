---
title: Vụ Nổ Lớn
source: content/A1-astronomy/12-big-bang/index.md
source_hash: 9ac09c78
translator: agent:m1ch08
reviewed_by: ""
---

::: figure fig:bbg-opening {fig=a1-12-opening width=1}
Bức xạ phông vi sóng vũ trụ trên toàn bầu trời, như vệ tinh Planck đã thấy. Màu cho biết nhiệt độ trừ đi giá trị trung bình $\qty{2.7}{K}$, theo các bậc $\qty{25}{\micro K}$. Nguồn: ESA và Nhóm Hợp tác Planck, CC BY-SA 3.0 IGO [@planck2014], sách vẽ lại theo các ô $\qty{2}{\degree}$.
:::

Hãy nhìn lên bầu trời vào một đêm quang, xa ánh đèn thành phố. Giữa các ngôi sao bầu trời tối đen, và bầu trời đen ấy là một trong những manh mối cổ nhất về lịch sử của vũ trụ. Vào những năm 1820, Wilhelm Olbers hỏi vì sao trời lại tối, nếu các ngôi sao trải ra không có tận cùng. Người ta mất hơn một thế kỉ để tìm ra câu trả lời: vũ trụ không chiếu sáng từ muôn đời.

Chương 11 cho thấy các thiên hà đang rời xa nhau, càng xa thì rời đi càng nhanh. Cho cuốn phim ấy chạy ngược, và chúng xích lại gần nhau hơn. Khoảng 13,8 tỉ năm trước, toàn bộ vật chất mà ta thấy bị dồn lại với nhau, nóng và đặc. Lí thuyết về quá khứ nóng và đặc ấy là **Vụ Nổ Lớn**. Đó không phải lí thuyết về một vụ nổ ở một chỗ. Nó mô tả một vũ trụ từng nóng và đặc ở khắp nơi, rồi từ đó loãng dần và nguội dần. Câu hỏi của chương này là: bằng chứng ở đâu?

@sec:bbg-dark-night bắt đầu với bầu trời tối. @sec:bbg-expansion mô tả sự giãn nở bằng một con số, hệ số tỉ lệ, và đọc dịch chuyển đỏ của một thiên hà ở xa như sự kéo giãn ánh sáng của nó. @sec:bbg-hot-past theo ánh sáng của vũ trụ sơ khai khi nó nguội đi, cho đến lúc khí trở nên trong suốt. @sec:bbg-cmb tìm thấy ánh sáng ấy ngày nay, dưới dạng bức xạ phông vi sóng vũ trụ. @sec:bbg-light-elements cân những nguyên tố nhẹ được tạo ra trong vài phút đầu, và @sec:bbg-age-and-fate tìm tuổi của vũ trụ rồi theo sự giãn nở của nó vào tương lai. Ở @sec:bbg-firas-lab bạn tự khớp phổ của bức xạ phông vi sóng vũ trụ và tìm nhiệt độ của nó. @sec:bbg-misconceptions sửa sáu lỗi thường gặp về Vụ Nổ Lớn.

## Mục tiêu

Sau chương này bạn có thể:

- giải thích vì sao bầu trời đêm tối, với một vũ trụ có tuổi hữu hạn;
- mô tả sự giãn nở bằng hệ số tỉ lệ $a(t)$, và đọc dịch chuyển đỏ của một thiên hà ở xa như sự kéo giãn ánh sáng của nó, $1 + z = 1/a$;
- chứng tỏ rằng nhiệt độ của bức xạ giảm theo $1/a$, và cho biết khi nào vũ trụ trở nên trong suốt;
- khớp một đường cong Planck với phổ của bức xạ phông vi sóng vũ trụ và tìm nhiệt độ của nó;
- giải thích vì sao khoảng một phần tư khối lượng vật chất thường là heli, được tạo ra trong vài phút đầu;
- cho biết tuổi của vũ trụ theo thời gian Hubble và theo mô hình đầy đủ, và nói sự giãn nở tăng tốc và năng lượng tối nghĩa là gì.

## Bạn đã sẵn sàng chưa?

Chương này dùng đường cong Planck, định luật Wien và dịch chuyển đỏ của Chương 5, cùng định luật nghịch đảo bình phương của Chương 4. Nó lấy định luật Hubble của Chương 11, $v = H_0 d$, với $H_0 = \qty{67.4}{km/s/Mpc}$. Hãy thử các câu hỏi, và nếu trả lời sai, hãy đọc lại chỗ được ghi sau câu hỏi.

::: check chk:bbg-ready
1. Một ngôi sao cho thông lượng $F$ ở khoảng cách $d$. Cũng ngôi sao ấy cho thông lượng bao nhiêu ở $3d$? (@eq:tel-inverse-square)
2. Một vật đen có đỉnh phổ ở $\qty{500}{nm}$. Nhiệt độ của nó là bao nhiêu? (@eq:spc-wien)
3. Vạch có bước sóng nghỉ $\qty{656.3}{nm}$ được thấy ở $\qty{721.9}{nm}$. Tìm dịch chuyển đỏ $z$. (@eq:spc-redshift)
4. Nhiệt độ của một vật đen tăng gấp đôi. Công suất từ mỗi mét vuông tăng bao nhiêu lần? (@eq:spc-stefan)
5. Một thiên hà ở cách $\qty{100}{Mpc}$. Theo định luật Hubble với $H_0 = \qty{67.4}{km/s/Mpc}$, nó lùi ra xa nhanh đến đâu?
:::

## Dự đoán

Trước khi đọc tiếp, hãy đoán thử. Hãy hình dung một khu rừng trải ra không có tận cùng, nhìn từ một khoảng trống. Nhìn về đâu, đường ngắm của bạn cũng dừng trên một thân cây. Giả sử các ngôi sao lấp đầy không gian theo cùng cách ấy, không có tận cùng và từ muôn đời. Bầu trời đêm sẽ trông thế nào: tối, sáng như Mặt Trăng hay sáng như bề mặt Mặt Trời? @fig:bbg-predict cho thấy bầu trời đêm nay và để trống bầu trời kia cho bạn điền vào. Hãy ghi lại dự đoán của bạn. @sec:bbg-dark-night đưa ra câu trả lời.

::: figure fig:bbg-predict {fig=a1-12-predict width=0.8}
Bầu trời đêm sẽ trông thế nào nếu vũ trụ vô tận, không đổi và đầy sao? Hãy đoán trước khi đọc tiếp.
:::
