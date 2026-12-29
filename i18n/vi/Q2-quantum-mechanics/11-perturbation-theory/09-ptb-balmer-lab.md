---
title: "Thực hành: các vạch Balmer sau khi hiệu chỉnh"
source: content/Q2-quantum-mechanics/11-perturbation-theory/09-ptb-balmer-lab.md
source_hash: "6d84393c"
translator: agent
reviewed_by: ""
---

Ở Q1, bạn đã thử công thức của Bohr trên các vạch của hiđrô, và một độ lệch còn lại (@tbl:bhr-milestone). Ở Chương 8, bạn gặp lại độ lệch ấy, lần này trong các mức. Khi đó bạn có một nghi ngờ, nhưng chưa có phép tính nào (@lab:hyd-levels). Bây giờ bạn có công thức cho tốc độ và cho spin. Bài thực hành này là cột mốc của cả tập: hãy đưa từng hiệu ứng vào, rồi xem các độ lệch có khép lại không.

::: lab lab:ptb-balmer (Ba bước đến vạch đo được) {kind=data data=nist-levels}
*Mục tiêu.* Tính sáu vạch của hiđrô qua ba bước, và so mỗi bước với phép đo.

*Các con số lấy từ đâu.* @tbl:ptb-lines cho sáu vạch, mỗi vạch chỉ ứng với một cặp mức. Trong một ngọn đèn, chúng chồng lên nhau. Các nhà vật lí tách chúng ra bằng laser và các nguyên tử lạnh. NIST gộp những phép đo tốt nhất thành một danh sách các mức [@kramida2026]. Các bước sóng trong bảng được tính từ danh sách này. Chúng là bước sóng trong chân không.

| Vạch | Màu | Mức dưới | Mức trên | $\lambda$ đo được (nm) |
| --- | --- | --- | --- | --- |
| A | đỏ | $2\mathrm{p}_{3/2}$ | $3\mathrm{d}_{5/2}$ | 656.46647 |
| B | đỏ | $2\mathrm{p}_{1/2}$ | $3\mathrm{d}_{3/2}$ | 656.45226 |
| C | lam lục | $2\mathrm{p}_{3/2}$ | $4\mathrm{d}_{5/2}$ | 486.27195 |
| D | tím | $2\mathrm{p}_{1/2}$ | $5\mathrm{d}_{3/2}$ | 434.16472 |
| E | đỏ | $2\mathrm{s}_{1/2}$ | $3\mathrm{p}_{3/2}$ | 656.45377 |
| F | lam lục | $2\mathrm{s}_{1/2}$ | $4\mathrm{p}_{3/2}$ | 486.26449 |

: Sáu vạch đơn của dãy Balmer, trong chân không. {#tbl:ptb-lines}

*Công thức.* Độ sâu của một mức, viết thành số sóng, là
$$ T = \frac{R_\mathrm{H}}{n^2} + \frac{A}{n^3}\left(X - \frac{3}{4n}\right) , \qquad R_\mathrm{H} = \qty{109677.5834}{cm^{-1}} , \qquad A = \alpha^2R_\mathrm{H} = \qty{5.8405}{cm^{-1}} . $$ {#eq:ptb-depth}
Ở bước thứ nhất, bạn bỏ số hạng có $A$. Ở bước thứ hai, bạn đưa tốc độ vào, với $X = 1/(l + \frac12)$ từ @eq:ptb-speed. Ở bước thứ ba, bạn thêm spin, và $X = 1/(j + \frac12)$ như trong @eq:ptb-fine.

*Các bước làm.* Bạn cần một máy tính cầm tay hiện mười chữ số, hoặc một bảng tính.

1. Đổi mỗi bước sóng đo được thành số sóng: lấy $10^7$ chia cho $\lambda$ tính bằng nanômét, bạn được $\mathrm{cm^{-1}}$. Giữ bốn chữ số sau dấu phẩy.
2. Bước thứ nhất. Tính $T_\mathrm{low} - T_\mathrm{up}$ chỉ với $R_\mathrm{H}/n^2$. Lấy số sóng đo được trừ đi nó.
3. Nhân phần dư với 29,979. Phép nhân này đổi $\mathrm{cm^{-1}}$ sang gigahéc. Ghi lại kết quả cùng với dấu của nó.
4. Bước thứ hai. Với mỗi mức, tính số hạng có $A$ và $X = 1/(l + \frac12)$. Hiệu chỉnh vạch của bạn, rồi ghi phần dư mới.
5. Bước thứ ba. Làm lại như thế với $X = 1/(j + \frac12)$.
6. Vẽ các phần dư của mỗi vạch theo thứ tự ba bước.
7. Nhìn cột thứ ba. Những vạch nào vẫn còn phần dư lớn hơn sai số làm tròn của bạn? Các vạch ấy có điểm gì chung?
:::

Hãy tự tay tính vạch A. Với các vạch khác, một bảng tính sẽ tiết kiệm cho bạn cả một buổi tối.

## Bạn sẽ thấy gì

| Vạch | Bước 1: các mức của Chương 8 | Bước 2: thêm tốc độ | Bước 3: thêm tốc độ và spin |
| --- | --- | --- | --- |
| A | 2.19 | $-3.23$ | $-0.01$ |
| B | 12.07 | 6.66 | 0.01 |
| C | 2.33 | $-3.48$ | $-0.01$ |
| D | 13.20 | 7.17 | 0.01 |
| E | 11.02 | $-21.85$ | $-1.04$ |
| F | 11.78 | $-22.47$ | $-1.04$ |

: Các phần dư tính bằng GHz: tần số đo được trừ tần số tính được. {#tbl:ptb-rests}

Hãy bắt đầu với độ lớn. Vạch đỏ có tần số $\qty{457000}{GHz}$. Cột đầu tiên là vài phần 100 000 của nó, đúng độ lệch mà bạn đã biết.

Bước thứ hai không khép độ lệch lại. Nó làm vài vạch tốt lên và vài vạch xấu đi, còn với các vạch E và F thì nó vượt xa mục tiêu. Electron 2s đến gần proton, nên tốc độ làm mức của nó đổi nhiều nhất. Nếu dừng ở đây, bạn sẽ nói rằng thuyết tương đối không phải là lời giải. Đó là một bài học hay về một hiệu chỉnh mới làm được một nửa.

Với bước thứ ba, các vạch từ A đến D rơi đúng vào chỗ của mình. Phần dư là $\qty{0.01}{GHz}$ trên $\qty{457000}{GHz}$, tức là hai đến ba phần trong một trăm triệu. Hai hằng số của tự nhiên, không chỉnh một con số nào, cho đúng hơn bảy chữ số, @fig:ptb-lab-rests.

::: figure fig:ptb-lab-rests {fig=q2-11-lab-rests width=1}
Phần dư của sáu vạch sau mỗi bước tính. (a) Cả ba bước. (b) Chỉ bước thứ ba, trên một thang mịn hơn mười lần. Các chấm đỏ là những vạch xuất phát từ 2s.
:::

## Gigahéc cuối cùng

Hai vạch giữ lại một phần dư $-\qty{1.04}{GHz}$. Cả hai đều có mức dưới là 2s. Phần dư của vạch đỏ và của vạch lam lục bằng nhau, nên mức trên không thể là nguyên nhân. Mức 2s nằm *cao hơn* công thức của ta khoảng một gigahéc.

Theo @eq:ptb-fine, các trạng thái $2\mathrm{s}_{1/2}$ và $2\mathrm{p}_{1/2}$ có năng lượng đúng bằng nhau. Bảng của bạn cho thấy điều đó không đúng. Đây là độ dịch mà Lamb và Retherford đã tìm ra bằng vi sóng [@lamb1947]. Ở đây, bạn thấy nó trong ánh sáng.

Còn trạng thái cơ bản? Trong bài thực hành của Chương 8, nó nằm sâu hơn $R_\mathrm{H}$ một khoảng $\qty{1.20}{cm^{-1}}$. Công thức của ta cho $A(1 - \frac34) = \qty{1.46}{cm^{-1}}$. Vậy bây giờ nó nằm sâu quá một phần tư đơn vị số sóng, tức là $\qty{8}{GHz}$. Vẫn là hiệu ứng ấy. Nó lớn gấp tám lần so với ở 2s, vì khả năng gặp electron ngay tại proton tỉ lệ với $1/n^3$.

Nguyên nhân là gì? Điện trường trong không gian trống không hoàn toàn yên. Nó có một chuyển động điểm không như cái lò xo của Chương 4, và nó lắc nhẹ electron. Một electron bị lắc thì cảm thấy lực hút của proton kém sắc nét hơn. Tập Q4 sẽ tính điều này. Lúc này bạn có một bản tổng kết trung thực: với mọi vạch trong bảng, lí thuyết của chương này đúng đến hai hoặc ba phần triệu. Vượt qua mức ấy là một điều mới.

*Bài này không cho thấy điều gì.* Bạn không tự đo các vạch này. Danh sách của NIST có dùng lí thuyết ở vài chỗ để nối các phép đo lại. Với các mức trong bảng, chính laser đã đo các tần số, tốt hơn nhiều so với mức bạn cần ở đây.

*Có thể sai ở đâu.* Nếu các phần dư của bước thứ nhất lớn hơn $\qty{100}{GHz}$, bạn đã lấy bước sóng trong không khí. Nếu một phần dư ở vạch đỏ sai $\qty{0.7}{GHz}$, hãy xem lại chữ số thứ ba sau dấu phẩy của bước sóng.

::: check chk:ptb-lab
1. Tính số hạng có $A$ trong @eq:ptb-depth cho $3\mathrm{d}_{5/2}$, khi chỉ có tốc độ và khi có cả tốc độ lẫn spin.
2. Một người bạn có phần dư $\qty{0.30}{GHz}$ cho vạch A ở bước thứ ba. Bước sóng bạn ấy dùng đã sai bao nhiêu?
3. Vạch từ $2\mathrm{s}_{1/2}$ đến $5\mathrm{p}_{3/2}$ không có trong bảng. Bạn đoán phần dư của nó sau bước thứ ba là bao nhiêu?
:::
