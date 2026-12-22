---
title: Nhịp tim và tuổi thọ
source: content/F1-estimation-scaling-and-dimensional-analysis/08-biological-scaling/04-bio-life-times.md
source_hash: "b892563c"
translator: agent:f1
reviewed_by: ""
---

Mỗi ngày chuột chù ăn lượng côn trùng gần bằng khối lượng của chính nó. Voi ăn cỏ và lá, mà tiêu hóa được chưa tới một nửa. Con nào ăn nhiều hơn so với cỡ của mình? Định luật Kleiber trả lời ngay, rồi dẫn tới những chiếc đồng hồ của cơ thể: nhịp tim và tuổi thọ.

## Công suất trên mỗi kilôgam

Chia @eq:bio-kleiber cho khối lượng. Mỗi kilôgam của con vật dùng công suất
$$ \frac{P}{m} = C m^{-1/4} . $$ {#eq:bio-per-kg}
Số mũ âm, nên mỗi kilôgam của con vật lớn dùng ít công suất hơn. Phép khớp với 422 loài thú của `mammal-bmr` cho số mũ $-0.291 \pm 0.008$ (@fig:bio-per-kg). Đó đúng là số mũ của đường thẳng khớp ở @sec:bio-kleiber trừ đi 1, như phải thế.

::: figure fig:bio-per-kg {fig=f1-08-per-kg width=0.8}
Công suất lúc nghỉ trên mỗi kilôgam của 422 loài thú trong `mammal-bmr`, trên các trục logarit. Đường màu nhấn là đường khớp. Đường đứt nét là định luật Kleiber tính cho mỗi kilôgam, kèm chuột chù và voi của @ex:bio-shrew-elephant.
:::

::: example ex:bio-shrew-elephant (Chuột chù và voi)
So sánh công suất trên mỗi kilôgam của chuột chù 10 g và voi 5 t, theo @eq:bio-per-kg.

*Chuột chù.* $P/m = 3.475 \times 0.010^{-1/4} = \qty{11.0}{W/kg}$.

*Voi.* $P/m = 3.475 \times 5000^{-1/4} = \qty{0.41}{W/kg}$.

*Tỉ số.* $(5000/0.010)^{1/4} = 26.6$.

*Ý nghĩa.* Mỗi kilôgam chuột chù cần công suất gấp khoảng 27 lần mỗi kilôgam voi. Thức ăn cũng cho thấy như vậy. Chuột chù thường, loài nặng từ 5 g đến 14 g, mỗi ngày ăn từ 80 % đến 90 % khối lượng của mình [@mammalsociety2026]. Voi châu Á nặng 2,75 t đến 5,4 t thì ăn 74 kg đến 150 kg, tức từ 1,4 % đến 5,5 % khối lượng [@nationalzoo2026]. Hai tỉ phần ấy chênh nhau từ 15 đến 66 lần. Đây chỉ là một phép thử thô. Côn trùng cho nhiều năng lượng hơn cỏ trên mỗi kilôgam, còn voi chỉ tiêu hóa được khoảng 44 % thức ăn.
:::

Cùng định luật ấy trả lời câu dự đoán ở đầu chương. Voi 4 t có khối lượng gấp khoảng 200 000 lần chuột nhắt 20 g. Nó cần thức ăn cho công suất gấp $200\,000^{3/4} \approx 9500$ lần, tức gấp khoảng 10 000 lần chứ không phải 200 000 lần.

## Nhịp tim

Con vật nhỏ đốt năng lượng nhanh thì cũng phải bơm máu nhanh. Năm 1945 Samuel Brody tập hợp nhịp tim lúc nghỉ của các loài thú [@brody1945]. Đường khớp của ông là
$$ f = \qty{217}{min^{-1}} \times m^{-0.27} , $$ {#eq:bio-heart}
với $m$ tính bằng kilôgam. Savage và các đồng nghiệp tìm được số mũ $-0.251$ trên một tập dữ liệu lớn hơn [@savage2004]. Cả hai đều gần $-1/4$. @fig:bio-heart vẽ định luật của Brody, từ chuột nhắt đến cá voi xanh.

::: figure fig:bio-heart {fig=f1-08-heart width=0.8}
Nhịp tim lúc nghỉ của thú theo định luật Brody, trên các trục logarit. Các dấu là giá trị của định luật tại khối lượng của bốn con vật, không phải số đo.
:::

Vì sao lại là $-1/4$? Giả sử tim chiếm cùng một tỉ phần khối lượng ở con vật nhỏ và con vật lớn. Khi đó mỗi nhịp đẩy ra một thể tích máu tăng theo $m$. Nhưng máu phải chở ôxi cho một công suất chỉ tăng theo $m^{3/4}$. Vậy số nhịp mỗi giây phải tăng theo $m^{3/4}/m = m^{-1/4}$.

## Tuổi thọ

Con vật lớn còn sống lâu hơn. Bộ dữ liệu `mammal-bmr` cho tuổi thọ dài nhất được ghi nhận của 1023 loài thú. @fig:bio-lifespan vẽ chúng theo khối lượng. Dơi nằm tách khỏi phần còn lại, vì chúng sống lâu hơn hẳn các loài thú khác cùng cỡ. Cá voi và cá heo có khối lượng lớn nhất và sống lâu nhất, nhưng vẫn nằm gần đường của các loài khác.

::: figure fig:bio-lifespan {fig=f1-08-lifespan width=1}
Tuổi thọ dài nhất được ghi nhận của 1023 loài thú trong `mammal-bmr` theo khối lượng trưởng thành, trên các trục logarit. Các chấm rỗng là dơi, còn các dấu nhân là cá voi và cá heo. Đường màu nhấn là đường khớp với 884 loài thú còn lại. Điểm của con người được đánh dấu.
:::

Bỏ dơi và cá voi ra, phép khớp cho $t_\text{life} \propto m^{0.196 \pm 0.006}$. So với đường khớp này, 102 loài dơi trung bình nằm cao hơn 0,37 theo $\log_{10}$, nên chúng sống lâu hơn gấp đôi. Còn 37 loài cá voi và cá heo thì trung bình nằm thấp hơn 0,02, với độ lệch chuẩn 0,14, nên chúng nằm trên đường thẳng. Ta bỏ chúng ra khỏi phép khớp chỉ để so với phép khớp của De Magalhães và các đồng nghiệp. Các tác giả này bỏ cá voi vì phần lớn số liệu của chúng lấy từ con vật ngoài tự nhiên, thường bằng phương pháp gián tiếp [@demagalhaes2007]. Khi bỏ cả dơi, họ tìm được 0,193 trên một phiên bản trước của cùng cơ sở dữ liệu. Số mũ gần $1/4$ nhưng thấp hơn một chút. Tuổi thọ dài nhất là một kỉ lục chứ không phải giá trị trung bình. Nó tăng theo số con vật mà người ta đã theo dõi, nên độ tản mát lớn.

## Số nhịp tim trong một đời

Nhân nhịp tim với tuổi thọ. Nếu $f \propto m^{-1/4}$ và $t_\text{life} \propto m^{1/4}$ thì số nhịp tim trong một đời,
$$ N_\mathrm{b} = f \, t_\text{life} , $$ {#eq:bio-beats}
không phụ thuộc vào khối lượng. @fig:bio-heartbeats kiểm tra điều này với định luật Brody cho $f$ và các kỉ lục của AnAge cho $t_\text{life}$.

::: figure fig:bio-heartbeats {fig=f1-08-heartbeats width=0.8}
Số nhịp tim trong đời dài nhất được ghi nhận của 884 loài thú, tính từ định luật Brody cho nhịp tim và các kỉ lục của `mammal-bmr`, trên các trục logarit. Đường màu nhấn là đường khớp, đường đứt nét là trung vị. Chuột nhắt, người và voi được đánh dấu.
:::

Dải gần như nằm ngang. Độ dốc của nó là $-0.074 \pm 0.006$, nên con vật nặng gấp 1000 lần có ít hơn khoảng 40 % số nhịp. Trung vị là $1.35 \times 10^{9}$ nhịp, và 80 % số loài nằm giữa $0.71 \times 10^{9}$ và $2.8 \times 10^{9}$. Levine cho $7.3 \times 10^{8}$ nhịp ở thú, với độ lệch chuẩn $5.6 \times 10^{8}$ [@levine1997]. Trung vị của chúng ta lớn hơn, vì đời dài kỉ lục thì dài hơn đời thường gặp.

::: example ex:bio-beats (Chuột nhắt và voi)
AnAge cho chuột nhắt nhà 20,5 g tuổi thọ dài nhất 4,0 năm, và voi châu Phi 4,8 t tuổi thọ dài nhất 65 năm. Tìm số nhịp tim trong mỗi đời theo @eq:bio-heart.

*Chuột nhắt.* $f = 217 \times 0.0205^{-0.27} = \qty{620}{min^{-1}}$. Một năm có $5.26 \times 10^{5}$ phút, nên $N_\mathrm{b} = 620 \times 4.0 \times 5.26 \times 10^{5} = 1.30 \times 10^{9}$.

*Voi.* $f = 217 \times 4800^{-0.27} = \qty{22.0}{min^{-1}}$, và $N_\mathrm{b} = 22.0 \times 65 \times 5.26 \times 10^{5} = 7.5 \times 10^{8}$.

*Ý nghĩa.* Voi sống lâu gấp 16 lần, còn tim nó đập chậm hơn 28 lần. Số nhịp tim của hai đời sống chênh nhau chưa tới 2 lần. Con số ấy là một quy luật trong dữ liệu, chứ không phải một ngân sách cố định mà mỗi trái tim tiêu dần.
:::

Con người nằm xa dải, với khoảng $4.6 \times 10^{9}$ nhịp. Một đời kỉ lục 122 năm cùng nhịp tim gần giá trị của định luật khiến con người thành ngoại lệ. Một định luật về trung bình nói được rất ít về một loài riêng lẻ.

::: check chk:bio-life-times
1. Chuột nhắt nặng 25 g, người nặng 70 kg. Theo @eq:bio-per-kg, mỗi kilôgam chuột dùng công suất gấp bao nhiêu lần?
2. Một loài thú 400 kg có nhịp tim lúc nghỉ 40 lần mỗi phút. Giá trị này có gần định luật Brody không?
3. Vì sao số nhịp tim trong một đời gần như như nhau ở mọi loài thú, xét theo hai số mũ?
:::
