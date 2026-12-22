---
title: "Thực hành: phổ của một giọng nói"
source: content/M2-oscillations-and-waves/09-fourier-analysis/06-fou-voice-spectrum.md
source_hash: "1c546cee"
translator: agent:e1ch03
reviewed_by: ""
---

Bài thực hành này dùng các công cụ của chương cho chính giọng nói của bạn. Bạn dùng điện thoại ghi âm năm nguyên âm, một tiếng huýt sáo và một dây đàn được gảy, rồi một chương trình ngắn tính phổ của mỗi bản ghi. Từ các phổ, bạn đọc độ cao và hai formant đầu tiên của mỗi nguyên âm, độ rộng của vạch của tiếng huýt sáo với các đoạn có nhiều độ dài khác nhau, và các họa âm vắng mặt của dây đàn. Phổ âm thanh của [phyphox]{.idx} cho thấy cùng các phổ đó ngay lúc bạn phát âm, để kiểm tra. Các bảng và đồ thị của bài thực hành này là số đọc mô phỏng, tính từ giọng nói mô hình của @sec:fou-voice, không phải một phép đo.

## Đọc một phổ {#sec:fou-lab-reading}

Chương trình của @sim:fou-fourier đọc một bản ghi ở [định dạng WAV]{.idx}, lấy một đoạn của nó, và tính biên độ của đoạn đó với cửa sổ Hann tại mỗi tần số. Phần lõi của nó là hàm dưới đây, lấy từ `examples/M2/spectrum`, kèm một bài kiểm thử với một âm đơn tại một vạch và tại hai mép của vạch. Đó là tổng của @eq:fou-dft với cửa sổ của @eq:fou-hann, tại một tần số $f$ bất kì, được nhân với hệ số sao cho một âm đơn biên độ $A$ tại $f$ cho ra $A$.

```go file=examples/M2/spectrum/spectrum.go region=at
var s complex128 // the sum of w_n x_n e^{-2 pi i f n dt}
sw := 0.0
for i := range x {
    s += complex(x[i]*w[i], 0) * cmplx.Rect(1, -2*math.Pi*f*float64(i)*dt)
    sw += w[i]
}
return 2 * cmplx.Abs(s) / sw // a tone of amplitude A at f gives A
```

Một đoạn dài $t_w = \qty{0.25}{s}$ ở $\qty{48}{kHz}$ có 12000 mẫu, và theo @eq:fou-bin các ô của nó cách nhau $1/t_w = \qty{4}{Hz}$. Chương trình tìm từng đỉnh và tinh chỉnh tần số của nó bằng một parabol qua ba ô, đến một phần nhỏ của một ô.

*Độ cao.* Các vạch của một nguyên âm nằm tại $nf_1$. Vạch 10 nằm xa điểm không gấp mười lần vạch 1, nên tần số của nó chia cho 10 cho ra $f_1$ với sai số chỉ bằng một phần mười sai số của một lần đọc, như trong @ex:fou-pitch.

*Các formant.* Một formant là một đỉnh của đường bao, và nó không nhất thiết nằm trên một vạch. Vạch mạnh nhất của một cái bướu là vạch gần đỉnh bướu nhất, nên nó nằm trong khoảng $f_1/2$ quanh formant. Với một giọng ở $\qty{125}{Hz}$, khoảng này là chừng $\qty{60}{Hz}$: 20 phần trăm của một $F_1$ gần $\qty{300}{Hz}$, và 3 phần trăm của một $F_2$ gần $\qty{2000}{Hz}$.

*Độ rộng của một vạch.* Một âm đều cho một đỉnh Hann mà chiều cao giảm còn một nửa ở một ô về mỗi phía, như @exr:fou-hann-bins cho thấy trên các ô. Vậy độ rộng toàn phần của đỉnh ở nửa chiều cao là hai ô,
$$ f_w = \frac{2}{t_w} , $$ {#eq:fou-lab-width}
với một đoạn bất kì của một âm đều. Đây là quy tắc thô @eq:fou-rough-rule, với con số 2 cho cửa sổ Hann và cho độ rộng ở nửa biên độ. Một âm thanh có độ cao trôi dạt trong đoạn cho một đỉnh rộng hơn.

*Các họa âm vắng mặt.* Một dây đàn dài $L$ được gảy tại khoảng cách $d$ tính từ ngựa đàn có các họa âm với biên độ
$$ a_n \propto \frac{\lvert\sin(n\pi d/L)\rvert}{n} , $$ {#eq:fou-lab-pluck}
như @sec:fou-whistle-guitar đã tìm ra với $d = L/5$. Họa âm $n$ vắng mặt khi $nd/L$ là một số nguyên, vì khi đó chỗ gảy nằm trên một nút của họa âm đó.

::: lab lab:fou-voice-spectrum (Phổ của một giọng nói) {kind=home kit=phone}
*Mục tiêu.* Phần một: ghi âm các nguyên âm của các từ hod, head, heed, hawed và who'd trên cùng một nốt đều, và đọc độ cao cùng các formant $F_1$ và $F_2$ của mỗi nguyên âm từ phổ của nó. Đặt năm nguyên âm vào mặt phẳng của @fig:fou-vowels (b). Phần hai: đọc độ rộng của vạch của một tiếng huýt sáo đều với các đoạn có năm độ dài, và kiểm tra @eq:fou-lab-width. Phần ba: gảy một dây đàn tại một phần tư chiều dài của nó, và tìm các họa âm vắng mặt của @eq:fou-lab-pluck.

*Dụng cụ.* Một điện thoại có ứng dụng miễn phí phyphox, và một ứng dụng ghi âm lưu được tệp WAV ở $\qty{48}{kHz}$ hoặc $\qty{44.1}{kHz}$. Chương trình miễn phí [Audacity]{.idx} trên máy tính chuyển được các tệp khác thành tệp WAV và cho thấy chỗ mỗi âm bắt đầu. Một máy tính có trình biên dịch Go miễn phí và thư mục `sims` của cuốn sổ tay này, cho chương trình của @sim:fou-fourier. Một cây guitar, hoặc một sợi dây nylon kéo căng qua hai cây bút chì, như trong @lab:stw-string-tube. Một chồng sách, một thước dây, và một căn phòng yên tĩnh có đồ đạc mềm, ít vang hơn một căn phòng trống.

*Lắp đặt.* @fig:fou-lab-setup cho thấy cách lắp đặt theo đúng tỉ lệ.

1. Đặt chồng sách lên bàn, và đặt điện thoại nằm trên cùng với micro hướng về phía bạn.
2. Ngồi sao cho miệng bạn ngang độ cao của điện thoại và cách micro \qty{20}{cm}. Gần hơn, hơi thở của bạn phả tới micro; xa hơn, tiếng vang của phòng to hơn.
3. Tắt quạt và các máy khác có tiếng ù.

::: figure fig:fou-lab-setup {fig=m2-09-lab-setup width=1}
Cách lắp đặt, theo đúng tỉ lệ. (a) Điện thoại trên một chồng sách, với micro cách miệng \qty{20}{cm}. (b) Một dây đàn guitar dài \qty{65}{cm}, được gảy tại một phần tư chiều dài tính từ ngựa đàn, với độ dịch chuyển vẽ lớn hơn thực tế. Đường cong màu xám là họa âm 4. Hãy tìm nút của họa âm 4 tại chỗ gảy.
:::

*Phần một, cách làm.*

1. Mở phổ âm thanh của phyphox, và hát "a" ở một nốt thấp dễ hát với bạn. Các vạch phải cách đều nhau. Nếu chúng dao động, hãy giữ nốt đều hơn.
2. Bắt đầu ghi âm. Đọc các nguyên âm của hod, head, heed, hawed và who'd trên cùng một nốt, mỗi nguyên âm giữ chừng \qty{2}{s}, với một quãng nghỉ ngắn giữa chúng. Giữ nguyên khoảng cách tới điện thoại.
3. Chép tệp sang máy tính, và tìm thời điểm ở giữa mỗi nguyên âm, trong Audacity hoặc từ đồ thị của ứng dụng ghi âm.
4. Trong thư mục `sims`, chạy chương trình trên một đoạn \qty{0.25}{s} ở giữa mỗi nguyên âm, như `go run ./M2/fourier -wav vowels.wav -from 3.5 -dur 0.25 -out hod`. Nó in ra các đỉnh cùng mức của chúng và ghi chúng vào tệp `wav_peaks.csv`.

*Phần một, phân tích.*

1. Đánh số các đỉnh từ thấp nhất. Kiểm tra rằng vạch 10 gần gấp mười lần vạch 1, và chia tần số của nó cho 10 để có $f_1$.
2. Tìm hai cái bướu đầu tiên của các vạch. Bỏ qua âm cơ bản: nó mạnh trong mọi nguyên âm vì nguồn mạnh nhất ở đó. Ghi lại số thứ tự và tần số của vạch mạnh nhất của mỗi bướu, làm $F_1$ và $F_2$.
3. Vẽ $F_1$ theo $F_2$ cho năm nguyên âm trên một bản sao của @fig:fou-vowels (b), với một thanh sai số $f_1/2$ theo mỗi hướng.
4. Ngân lại từng nguyên âm trước điện thoại đang mở phổ âm thanh của phyphox, và kiểm tra rằng ứng dụng cho thấy cùng các cái bướu.

*Phần một, số đọc mô phỏng.* Đây là số đọc mô phỏng, không phải một phép đo. Chúng được tính từ giọng nói mô hình của @sec:fou-voice, với độ cao dao động 0,4 phần trăm, như một nốt được giữ. Các formant là của một người đọc mô hình, cao hơn 2 đến 7 phần trăm so với các giá trị trung bình cho nam giới [@peterson1952].

| Từ | Vạch 10 (Hz) | $f_1$ (Hz) | Vạch của $F_1$ | $F_1$ (Hz) | Vạch của $F_2$ | $F_2$ (Hz) |
| --- | --- | --- | --- | --- | --- | --- |
| hod | 1223,6 | 122,4 | 6 | 734 | 9 | 1101 |
| head | 1253,5 | 125,4 | 4 | 501 | 15 | 1881 |
| heed | 1291,7 | 129,2 | 2 | 258 | 18 | 2326 |
| hawed | 1227,8 | 122,8 | 5 | 614 | 7 | 860 |
| who'd | 1276,0 | 127,6 | 2 | 255 | 7 | 893 |

@fig:fou-lab-vowels cho thấy ba trong số các phổ. Độ cao không giống nhau ở năm nguyên âm, dù người đọc đã cố giữ một nốt: nó trải từ \qty{122.4}{Hz} đến \qty{129.2}{Hz}. Vậy nửa độ cao, tức sai số của một formant, nằm giữa \qty{61}{Hz} và \qty{65}{Hz}.

::: figure fig:fou-lab-vowels {fig=m2-09-lab-vowels width=1}
Các vạch của ba nguyên âm trong số đọc mô phỏng, tính bằng decibel dưới vạch mạnh nhất. Chấm rỗng đánh dấu vạch 10, và hai vạch có màu là các số đọc của $F_1$ và $F_2$, với tần số của chúng tính bằng hertz. Hãy đếm các vạch từ không đến chấm rỗng trong mỗi phổ.
:::

@fig:fou-lab-formants đặt năm số đọc vào mặt phẳng của các formant. Mỗi số đọc nằm trong khoảng \qty{45}{Hz} quanh giá trị trung bình của Peterson và Barney cho cùng từ. Với năm từ theo thứ tự của bảng, $F_1$ lệch \qty{4}{Hz}, \qty{-29}{Hz}, \qty{-12}{Hz}, \qty{44}{Hz} và \qty{-45}{Hz}. $F_2$ lệch \qty{11}{Hz}, \qty{41}{Hz}, \qty{36}{Hz}, \qty{20}{Hz} và \qty{23}{Hz}. Cả mười độ lệch đều nhỏ hơn nửa độ cao, nên các nguyên âm của người đọc nằm đúng chỗ các nguyên âm của nam giới. Mặt phẳng phân biệt được năm nguyên âm. Cặp gần nhau nhất, hod và hawed, cách nhau \qty{120}{Hz} theo $F_1$ và \qty{241}{Hz} theo $F_2$, gấp hai và bốn lần sai số.

::: figure fig:fou-lab-formants {fig=m2-09-lab-formants width=0.8}
Số đọc mô phỏng của năm nguyên âm (có màu), với thanh sai số bằng nửa độ cao, và các giá trị trung bình cho nam giới của mười nguyên âm (màu xám) [@peterson1952]. Hãy so sánh mỗi điểm có màu với chấm xám của cùng từ.
:::

Người đọc mô hình có $F_1 = \qty{760}{Hz}$, \qty{560}{Hz}, \qty{290}{Hz}, \qty{590}{Hz} và \qty{320}{Hz}, và $F_2 = \qty{1150}{Hz}$, \qty{1880}{Hz}, \qty{2350}{Hz}, \qty{880}{Hz} và \qty{920}{Hz}, theo cùng thứ tự. Mỗi số đọc nằm trong khoảng \qty{65}{Hz} quanh các giá trị này, chừng nửa độ cao, như quy tắc dự đoán. Tám trong mười số đọc thấp hơn. Các vạch của nguồn giảm theo $1/n$, nên trong hai vạch cách đều một formant, vạch thấp hơn thì mạnh hơn.

*Phần hai, cách làm.*

1. Huýt sáo một nốt đều trong \qty{2}{s}, và ghi âm nó.
2. Chạy chương trình trên các đoạn \qty{0.02}{s}, \qty{0.05}{s}, \qty{0.1}{s}, \qty{0.2}{s} và \qty{0.5}{s} từ cùng một điểm bắt đầu, với `-step 0.5` để phổ có một điểm sau mỗi \qty{0.5}{Hz}.
3. Trong mỗi tệp `wav.csv`, tìm hai tần số ở hai bên đỉnh mà tại đó mức thấp hơn đỉnh 6,0 dB, tức là biên độ còn một nửa. Hiệu của chúng là $f_w$.

*Phần hai, phân tích.* Vẽ $f_w$ theo $1/t_w$. Theo @eq:fou-lab-width, các điểm nằm trên một đường thẳng qua gốc với hệ số góc 2.

*Phần hai, số đọc mô phỏng.* Đây là số đọc mô phỏng, không phải một phép đo, của một tiếng huýt sáo mô hình ở \qty{1500}{Hz} có độ cao trôi dạt \qty{3}{Hz} trong khoảng một giây. Họa âm thứ hai của nó thấp hơn vạch 34 dB, nên một tiếng huýt sáo gần với một âm đơn.

| $t_w$ (s) | 0,02 | 0,05 | 0,1 | 0,2 | 0,5 |
| --- | --- | --- | --- | --- | --- |
| $f_w$ (Hz) | 100,0 | 40,0 | 20,0 | 10,0 | 4,57 |
| $t_wf_w$ | 2,00 | 2,00 | 2,00 | 2,00 | 2,29 |

Với bốn đoạn ngắn hơn, tích bằng 2,00, như @eq:fou-lab-width dự đoán, và @fig:fou-lab-whistle-string (a) cho thấy chúng nằm trên đường thẳng. Một đoạn ngắn hơn mười lần cho một vạch rộng hơn mười lần: đây là @sec:fou-bursts với chính tiếng huýt sáo của bạn. Đoạn dài nhất cho \qty{4.57}{Hz} thay vì \qty{4.00}{Hz}. Trong nửa giây, tiếng huýt sáo trôi dạt vài hertz, và đỉnh cho thấy cả sự trôi dạt lẫn độ dài của đoạn.

*Phần ba, cách làm.*

1. Lên dây A buông của cây guitar ở \qty{110}{Hz}, bằng phổ âm thanh của phyphox.
2. Đo chiều dài $L$ của dây từ lược đàn đến ngựa đàn, và đánh dấu điểm cách ngựa đàn $L/4$ bằng một mẩu băng dính nhỏ.
3. Gảy dây tại dấu bằng một miếng gảy, và ghi âm \qty{2}{s}.
4. Chạy chương trình trên \qty{0.25}{s} bắt đầu \qty{0.2}{s} sau khi gảy, và ghi lại mức của các vạch 1 đến 10.

*Phần ba, số đọc mô phỏng.* Đây là số đọc mô phỏng, không phải một phép đo. Chúng được tính từ @eq:fou-lab-pluck cho một dây dài \qty{65}{cm} được gảy tại $d = \qty{15.9}{cm}$, tức $0{,}245L$, có thêm ảnh hưởng của thân đàn lên âm sắc, tới 2,5 dB. Các mức tính bằng decibel dưới vạch mạnh nhất.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Mức (dB) | 0,0 | -6,4 | -10,0 | -31,9 | -17,1 | -16,5 | -16,4 | -34,5 | -19,9 | -20,0 |

@fig:fou-lab-whistle-string (b) cho thấy các mức. Các vạch 4 và 8 thấp hơn các vạch bên cạnh từ 15 dB đến 22 dB, nên chúng là các họa âm vắng mặt, và $d/L = 1/4$. Chúng không bằng không, vì miếng gảy không nằm đúng nút tại $L/4 = \qty{16.25}{cm}$ mà cách nút \qty{3}{mm}. Với $d/L = 0{,}245$, @eq:fou-lab-pluck đặt vạch 4 ở $\lvert\sin(0{,}98\pi)\rvert/4 = 0{,}0157$ và vạch 1 ở $\sin(0{,}245\pi) = 0{,}696$, một tỉ số $0{,}0226$, hay $-32{,}9$ dB, lệch số đọc không quá 1,0 dB. Các vạch khác lệch khỏi các mức lí tưởng cho $d = L/4$ đến 4 dB. Thân của cây guitar bức xạ một số tần số tốt hơn các tần số khác.

::: figure fig:fou-lab-whistle-string {fig=m2-09-lab-whistle-string width=1}
Số đọc mô phỏng, không phải một phép đo. (a) Độ rộng toàn phần ở nửa chiều cao của vạch của một tiếng huýt sáo theo nghịch đảo độ dài của đoạn, với đường $f_w = 2/t_w$ (nét đứt). (b) Mức của các họa âm 1 đến 10 của một dây được gảy gần một phần tư chiều dài (các cột), và các mức lí tưởng cho một lần gảy tại $L/4$ (chấm rỗng). Hãy tìm điểm trong (a) rời khỏi đường thẳng, và hai cột ngắn trong (b).
:::

*Ghi chép của bạn.* Lập ba bảng và ba đồ thị. Nếu vạch 10 không gần gấp mười lần vạch 1, có thể bạn đã bỏ sót một âm cơ bản yếu, hoặc đã đếm một đỉnh nhiễu là một vạch. Nếu các vạch của một nguyên âm bị nhòe ở tần số cao, độ cao của bạn đã thay đổi trong đoạn. Hãy lấy một đoạn ngắn hơn, hoặc giữ nốt đều hơn. Nếu các số đọc $F_1$ của heed và who'd trông giống nhau, đó là điều bình thường. Chúng chênh nhau ít hơn nửa độ cao, và các vạch không thể tách chúng ra.

::: safety
Vặn nhỏ loa để bảo vệ thính giác khi bạn nghe lại các bản ghi, và cũng để tai nghe nhỏ tiếng. Giữ điện thoại khô ráo. Hát và huýt sáo nhẹ nhàng, ở các nốt dễ với bạn, và dừng lại nếu cổ họng bị đau. Một dây đàn guitar có thể đứt khi bạn lên dây, nên hãy giữ mặt tránh xa dây trong khi bạn vặn khóa đàn.
:::
:::
