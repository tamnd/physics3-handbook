---
title: Kiểm tra cột mốc
source: content/A1-astronomy/99-back/05-a1-milestone-check.md
source_hash: "dee204cd"
translator: agent:m1ch08
reviewed_by: ""
---

Cuốn sách đã leo từ một cây que dưới nắng lên đến tuổi của vũ trụ, mỗi lần một bậc. Mỗi bậc lấy thước đo của nó từ bậc ngay dưới. Trang này leo lại năm bậc đó với các con số của các bài thực hành và các ví dụ. Hãy làm từng bước trên giấy trước khi đọc kết quả. Nếu một bước khó, hãy đọc lại mục ghi trong ngoặc.

Các số của các bài thực hành ở nhà là số đọc mô phỏng, không phải một phép đo. Hãy thay chúng bằng số liệu của chính bạn. Các bài thực hành dữ liệu dùng dữ liệu thật, và bạn có được các số của chúng khi chạy chúng.

## Kích thước của Trái Đất

*Góc.* Ở Hà Nội ngày 15 tháng 10 năm 2027, bóng ngắn nhất của một cây que cao $\qty{1.000}{m}$ dài $\qty{0.5647}{m}$. Vậy lúc giữa trưa Mặt Trời cách thiên đỉnh $z = \qty{29.455}{°} \pm \qty{0.057}{°}$ (@lab:ems-shadows).

*Chu vi.* Ngày hôm đó Mặt Trời đứng ngay trên đỉnh đầu ở vĩ độ $\qty{8.421}{°}$ Nam, cách vĩ tuyến của Hà Nội $\qty{3257}{km}$. Góc $z$ chiếm trong một vòng tròn đúng phần mà $\qty{3257}{km}$ chiếm trong chu vi, nên
$$ C = \frac{\qty{360}{°}}{\qty{29.455}{°}} \times \qty{3257}{km} = \qty{39810}{km} \pm \qty{77}{km} , \qquad R = \frac{C}{2\pi} = \qty{6336}{km} \pm \qty{12}{km} . $$

*So sánh.* Chu vi đi qua hai cực là $\qty{40008}{km}$, lớn hơn 0,5 phần trăm. Phần lớn chênh lệch là do Trái Đất bị dẹt. Dù không có sai số nào, phương pháp này vẫn cho $\qty{39820}{km}$ giữa hai vĩ tuyến này (@sec:ems-size-of-earth).

## Đơn vị thiên văn

*Thước đo.* Các định luật Kepler cho mọi khoảng cách trong Hệ Mặt Trời theo đơn vị thiên văn, nhưng không theo mét. Radar cho một khoảng cách theo mét, $d = c\tau/2$. Ở lần giao hội dưới ngày 23 tháng 3 năm 2025, Sao Kim cách ta $\qty{0.2806}{au}$, và một tiếng vọng sẽ mất $\qty{280}{s}$ (@ex:kep-radar-echo).

*Kết quả.* Tiếng vọng năm 1961 cho $\qty{149598845}{km}$, với sai số $\qty{250}{km}$ [@muhleman1962]. Đến năm 2009 sai số chỉ còn $\qty{3}{m}$ [@pitjeva2009]. Từ năm 2012 đơn vị thiên văn là chính xác, $\const[full]{au}$, và kích thước quỹ đạo của Trái Đất được đo theo nó (@sec:kep-au).

## Thị sai

*Với một chiếc điện thoại.* Hai bức ảnh chụp từ hai đầu một đường đáy cho thấy một tòa tháp dịch đi so với một ngọn đồi ở xa. Độ dịch, sau khi hiệu chỉnh thị sai của ngọn đồi, cho $d = \qty{356}{m} \pm \qty{8}{m}$. Bản đồ cho $\qty{352}{m}$, nên hai giá trị khớp nhau (@lab:dst-phone-parallax).

*Với Gaia.* Đường đáy bây giờ là quỹ đạo của Trái Đất, $\qty{1}{au}$. 514 thành viên của cụm Hyades có thị sai trung bình $\bar\varpi$ = 21,210 mas ± 0,108 mas. Hiệu chỉnh điểm không của Gaia cộng thêm 0,046 mas, thành 21,256 mas. Khi thị sai tính bằng mas, khoảng cách tính bằng parsec là 1000 chia cho thị sai:
$$ d = \frac{1000}{21.256}\ \mathrm{pc} = \qty{47.05}{pc} \pm \qty{0.24}{pc} . $$
Độ bất định là 0,5 phần trăm, hay 0,011 cấp trong môđun khoảng cách (@lab:dst-hyades). Một phép khớp chuyển động của cùng cụm sao này trong Gaia DR2 cho $\qty{47.50}{pc} \pm \qty{0.15}{pc}$ [@babusiaux2018]. Hai giá trị chênh nhau 1,6 lần sai số của hiệu, nên chúng khớp nhau.

## Các sao Cepheid

*Định luật.* Gaia cho thị sai của 230 sao Cepheid trong Ngân Hà, và từ đó cho cấp sao tuyệt đối của chúng. Một phép khớp có trọng số cho định luật Leavitt, @eq:hub-period-luminosity:
$$ M_V = -3.96 - 2.42 \left[ \log_{10}(P/\qty{1}{d}) - 1 \right] , $$
với sai số 0,01 ở điểm không và 0,04 ở độ dốc. Các ngôi sao tản ra 0,32 cấp quanh đường thẳng, nên một sao Cepheid cho khoảng cách của nó chính xác đến 15 phần trăm (@sec:hub-cepheids).

*Andromeda.* Sao Cepheid V1 của Hubble trong M31 có $P = \qty{31.4}{d}$ và $m_V = 19.4$. Định luật cho $M_V = -5.16$, nên môđun khoảng cách là 24,56 và
$$ d = \qty{10}{pc} \times 10^{24.56/5} = \qty{817}{kpc} \pm \qty{120}{kpc} . $$
Giá trị ngày nay là $\qty{783}{kpc} \pm \qty{25}{kpc}$ [@mcconnachie2012], nằm gọn trong sai số của một ngôi sao (@ex:hub-andromeda-distance).

*Sai số ẩn.* Hai thay đổi đã dời điểm không của phép khớp đi 0,37 cấp, tức 19 phần trăm khoảng cách. Đó là một định luật bụi khác và một độ lệch 0,022 mas của các thị sai. Độ tản của các ngôi sao bị trung bình hóa đi, còn sai số của điểm không thì không (@sec:hub-distance-ladder).

## Định luật Hubble

*Phép khớp.* Dịch chuyển đỏ của 11 thiên hà SDSS, theo khoảng cách siêu tân tinh của chúng từ Cosmicflows-4, cho độ dốc có trọng số
$$ H = \qty{69.68}{km/(s Mpc)} \pm \qty{1.24}{km/(s Mpc)} , $$
với $\chi^2 = 6.9$ cho 10 bậc tự do (@lab:hub-sdss). Các siêu tân tinh lấy điểm không từ các thiên hà có sao Cepheid, nên bậc này đứng trên tất cả các bậc bên dưới.

*Thời gian.* Một $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ bằng $1/(\qty{9.778e11}{yr})$, nên thời gian Hubble là
$$ \frac{1}{H} = \frac{\qty{9.778e11}{yr}}{69.68} = \qty{1.403e10}{yr} \pm \qty{0.025e10}{yr} . $$
Độ bất định ở điểm không của các khoảng cách góp thêm chừng 4 phần trăm, tức $0.6$ tỉ năm. Mô hình của nhóm Planck cho $1/H_0 = 14.5$ tỉ năm và tuổi 13,79 tỉ năm [@planck2020]. Tuổi ngắn hơn $1/H_0$ vì hấp dẫn đã làm chậm sự giãn nở trong phần lớn quá khứ (@sec:bbg-age-and-fate).

| Bậc | Ở đâu | Kết quả | Giá trị ngày nay |
| --- | --- | --- | --- |
| Trái Đất | @lab:ems-shadows | $C = \qty{39810}{km} \pm \qty{77}{km}$ | $\qty{39820}{km}$ theo phương pháp, $\qty{40008}{km}$ qua hai cực |
| đơn vị thiên văn | @sec:kep-au | $\qty{149598845}{km} \pm \qty{250}{km}$ (1961) | chính xác từ năm 2012 |
| thị sai, bằng điện thoại | @lab:dst-phone-parallax | tòa tháp $\qty{356}{m} \pm \qty{8}{m}$ | $\qty{352}{m}$ theo bản đồ |
| thị sai, bằng Gaia | @lab:dst-hyades | Hyades $\qty{47.05}{pc} \pm \qty{0.24}{pc}$ | $\qty{47.50}{pc} \pm \qty{0.15}{pc}$ từ DR2 |
| sao Cepheid | @ex:hub-andromeda-distance | M31 $\qty{817}{kpc} \pm \qty{120}{kpc}$ | $\qty{783}{kpc} \pm \qty{25}{kpc}$ |
| định luật Hubble | @lab:hub-sdss | $1/H = 14.03 \pm 0.25$ tỉ năm | tuổi 13,79 tỉ năm |

## Tự kiểm tra

1. Trước năm 2012 đơn vị thiên văn có sai số $\qty{3}{m}$. Sai số đó gây ra cho khoảng cách của cụm Hyades một sai số lớn chừng nào?
2. Vì sao Gaia không đo được khoảng cách của Thiên hà Andromeda bằng thị sai của nó?
3. Giả sử điểm không của định luật Leavitt sáng hơn 0,1 cấp. Khi đó bài thực hành sẽ cho $H$ và $1/H$ bằng bao nhiêu?

Đáp án. 1. Một thị sai cho khoảng cách theo đơn vị thiên văn, nên tỉ lệ sai số vẫn như cũ: $3/(1.496 \times 10^{11}) = 2.0 \times 10^{-11}$. Với $\qty{47.05}{pc}$, đó là $\qty{29000}{km}$, so với sai số $\qty{0.24}{pc}$, tức $\qty{7.4e12}{km}$. 2. Ở $\qty{783}{kpc}$, thị sai là $1/783\,000$ giây cung, tức 0,0013 mas. Các thị sai tốt nhất của Gaia có sai số chừng 0,02 mas, lớn gấp mười lăm lần. 3. Mọi sao Cepheid sẽ sáng hơn 0,1 cấp, nên mọi khoảng cách tăng lên $10^{0.02} = 1.047$ lần. Vận tốc giữ nguyên, nên $H = 69.68/1.047 = \qty{66.5}{km/(s Mpc)}$ và $1/H = 14.7$ tỉ năm.
