---
title: "Thực hành: con lắc trong Tracker"
source: content/S15-energy-momentum-and-rotation/04-energy-is-conserved/07-cen-track-lab.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

@sec:cen-pendulum cho quả nặng dao động mãi mãi, không có ma sát và lực cản. Con lắc thật mỗi lần dao động lại thấp hơn một chút, nên cơ năng của nó giảm. Cơ năng giảm nhanh thế nào? Trong bài thực hành này, bạn quay video con lắc khoảng \qty{20}{s}. Rồi bạn đánh dấu quả nặng bằng Tracker, như ở Tập S14 (@sec:vel-tracker-lab). Sau đó bảng tính cho $K$, $U_g$ và tổng của chúng ở mỗi điểm đánh dấu, cùng năng lượng ở mỗi điểm quay lui.

## Bài thực hành

::: lab lab:cen-track (Con lắc trong Tracker) {kind=home kit=phone}
*Mục tiêu.* Quay video con lắc dài khoảng \qty{1}{m} trong mười dao động toàn phần. Tìm $K$, $U_g$ và tổng của chúng trong hai dao động đầu, và đo năng lượng mất đi trong mỗi lần dao động.

*Dụng cụ.* Quả nặng 100 tới \qty{200}{g}, như chì câu cá hoặc túi nhỏ đựng đồng xu, và sợi dây mảnh, chắc. Giá treo vững chắc cao ít nhất \qty{1.3}{m} so với sàn, như cái móc ở khung cửa. Điện thoại quay được 60 hoặc 240 khung hình mỗi giây, đặt trên chồng sách hoặc giá ba chân nhỏ. Thước mét, cân nhà bếp và băng dính giấy. Máy tính có Tracker và bảng tính.

*Lắp đặt.* @fig:cen-lab-setup vẽ cách lắp đặt. Buộc quả nặng vào sợi dây, và treo lên giá. Dùng thước mét chỉnh chiều dài từ điểm treo tới tâm quả nặng bằng \qty{1.000}{m}. Đặt điện thoại cách khoảng \qty{2}{m}, ngang với điểm giữa sợi dây. Điện thoại phải nhìn vuông góc với mặt phẳng dao động. Kiểm tra trên màn hình rằng điểm treo và toàn bộ dao động đều nằm trong khung hình.

::: figure fig:cen-lab-setup {fig=s15-04-lab-setup width=0.9}
Cách lắp đặt bài thực hành (không theo tỉ lệ). (a) Điện thoại nhìn thấy gì. Quả nặng treo cách điểm treo \qty{1.000}{m}, và bạn thả nó ở góc 20°, khi tâm quả nặng lệch sang bên \qty{0.342}{m}. (b) Cách lắp đặt nhìn từ trên xuống. Điện thoại nhìn vuông góc với mặt phẳng dao động từ chỗ cách khoảng \qty{2}{m}.
:::

*Các bước.*

1. Trước khi bắt đầu, hãy ghi dự đoán của bạn. Tổng $K + U_g$ có giữ nguyên qua một lần dao động và qua mười lần dao động không?
2. Cân quả nặng bằng cân nhà bếp, và ghi khối lượng $m$ tính bằng kilôgam.
3. Bắt đầu quay, và quay quả nặng đứng yên trong hai giây.
4. Kéo quả nặng sang bên, giữ dây căng, cho tới khi tâm quả nặng lệch \qty{0.342}{m} so với vị trí nghỉ. Như vậy góc lệch là 20°.
5. Thả tay mà không đẩy, và quay khoảng \qty{20}{s}.
6. Mở video trong Tracker, và kiểm tra rằng Tracker dùng đúng tốc độ khung hình thật. Đặt bước nhảy để Tracker hiện một khung hình sau mỗi \qty{0.1}{s}. Ở 60 khung hình mỗi giây, đó là cứ sáu khung hình một lần.
7. Tìm một khung hình có quả nặng đứng yên. Đặt thước hiệu chuẩn từ điểm treo tới tâm quả nặng, với độ dài \qty{1.000}{m}. Đặt gốc tọa độ ở điểm treo, với trục $y$ hướng lên.
8. Tạo vệt chất điểm (point mass), và lấy khung hình bạn thả tay làm thời điểm không. Trong mỗi khung hình được hiện, giữ phím Shift và bấm chuột vào tâm quả nặng.
9. Chép $t$, $x$ và $y$ vào bảng tính. Với mỗi hàng, tìm góc $\theta$ từ $\tan\theta = x / (-y)$.
10. Tìm độ cao của mỗi điểm đánh dấu so với điểm thấp nhất, $h = L(1 - \cos\theta)$, theo @eq:cen-pendulum-height.
11. Với mỗi hàng, trừ hàng đầu và hàng cuối, lấy hai điểm đánh dấu ở hàng trên và hàng dưới. Đo khoảng cách thẳng giữa chúng, rồi chia cho \qty{0.2}{s} để được tốc độ $v$.
12. Tìm $K = \tfrac12 m v^2$, $U_g = m\,\const{g}\,h$ và tổng của chúng cho mỗi hàng. Vẽ cả ba đại lượng theo thời gian trong \qty{4}{s} đầu.
13. Tua video từng khung hình tới mỗi điểm quay lui ở phía bạn thả tay. Đọc góc ở đó, và tìm $U_g$, lúc ấy chính là toàn bộ năng lượng.

::: safety
Kéo mạnh thử giá treo trước khi treo quả nặng. Dùng quả nặng không quá \qty{200}{g}, và buộc chặt các nút. Giữ mặt, tay và điện thoại ra khỏi đường đi của quả nặng. Thả tay mà không đẩy, và không bao giờ quay quả nặng thành vòng tròn trọn vẹn.
:::
:::

Bước 11 tìm tốc độ trung bình trong \qty{0.2}{s}. Trong bài thực hành của Chương 3, gia tốc không đổi, nên tốc độ trung bình bằng tốc độ ở thời điểm giữa (@sec:kpe-fall-lab). Quả nặng của con lắc chuyển động trên cung tròn, và gia tốc của nó luôn thay đổi. Vì vậy ở đáy dao động, tốc độ trung bình trong \qty{0.2}{s} thấp hơn một chút so với tốc độ ở thời điểm giữa. Phần cuối của mục này tìm độ lớn của hiệu ứng đó.

Quả bóng lăn qua lăn lại trên đường ray cong, như dải nhựa uốn thành hình chữ U, cũng dùng được. Tuy vậy, quả bóng lăn giữ một phần động năng trong chuyển động quay, như Chương 11 giải thích. Khi đó tốc độ ở đáy thấp hơn tốc độ mà @sec:cen-roller-coaster cho, ngay cả khi không mất năng lượng. Quả nặng của con lắc không quay, nên năng lượng của nó dễ tính hơn.

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng. Máy tính đã tạo ra chúng để cho thấy bài thực hành loại này cho kết quả gì. Máy lấy quả nặng \qty{150}{g} trên sợi dây dài \qty{1.000}{m}, thả ở góc 20,0°. Biên độ giảm khoảng 1 phần trăm sau mỗi lần dao động, nên năng lượng giảm khoảng 2 phần trăm mỗi lần. Máy dùng $g = \const{g}$, 60 khung hình mỗi giây và \qty{20.2}{s} video. Máy cộng độ phân tán khoảng \qty{1.5}{mm} vào mỗi điểm đánh dấu, rồi làm tròn các điểm đánh dấu tới \qty{1}{mm}. Số đọc của chính bạn sẽ khác.

Một dao động toàn phần, đi và về, mất khoảng \qty{2.0}{s}. Lúc thả, quả nặng cao hơn điểm thấp nhất $h = \qty{1.000}{m} \times (1 - \cos 20{,}0^\circ) = \qty{60.3}{mm}$, nên $U_g = \qty{88.7}{mJ}$. @fig:cen-lab-plot vẽ ba năng lượng trong \qty{4}{s} đầu, gồm hai dao động toàn phần. $K$ và $U_g$ đều tăng giảm giữa không và khoảng \qty{88}{mJ}, hai lần trong mỗi dao động. Tổng của chúng nằm giữa \qty{81.9}{mJ} và \qty{88.9}{mJ}, gần với năng lượng lúc thả.

::: figure fig:cen-lab-plot {fig=s15-04-lab-plot width=1}
Năng lượng của con lắc theo thời gian trong hai dao động đầu (số đọc mô phỏng). Chấm tròn: $K$, đạt cực đại mỗi khi quả nặng qua đáy, và $U_g$, đạt cực đại ở mỗi điểm quay lui. Ô vuông: tổng của chúng, kèm thanh sai số do độ phân tán của các điểm đánh dấu. Đường nét đứt đánh dấu năng lượng lúc thả, \qty{88.7}{mJ}.
:::

::: example ex:cen-lab-row (Một hàng của bảng tính)
Kiểm tra hàng ở $t = \qty{0.5}{s}$, khi quả nặng qua đáy, và tìm độ bất định của tổng ở hàng đó.

Dữ kiện: $m = \qty{0.150}{kg}$; $L = \qty{1.000}{m}$; các điểm đánh dấu $(x, y)$ là $(\qty{0.106}{m}, \qty{-0.994}{m})$ ở \qty{0.4}{s}, $(\qty{0.003}{m}, \qty{-1.001}{m})$ ở \qty{0.5}{s} và $(\qty{-0.106}{m}, \qty{-0.996}{m})$ ở \qty{0.6}{s}; mỗi điểm $\pm\qty{1.5}{mm}$.

Ước lượng: ở đáy, gần như toàn bộ \qty{88.7}{mJ} phải là động năng, ứng với tốc độ $v = \sqrt{2 \times \const{g} \times \qty{0.0603}{m}} = \qty{1.09}{m/s}$.

*Tốc độ.* Từ \qty{0.4}{s} tới \qty{0.6}{s}, quả nặng đi ngang \qty{0.212}{m} và đi lên \qty{0.002}{m}. Khoảng cách thẳng là $\sqrt{(\qty{0.212}{m})^2 + (\qty{0.002}{m})^2} = \qty{0.212}{m}$, nên tốc độ là $v = \qty{0.212}{m} / \qty{0.2}{s} = \qty{1.06}{m/s}$.

*Các năng lượng.* Động năng là $K = \tfrac12 \times \qty{0.150}{kg} \times (\qty{1.06}{m/s})^2 = \qty{0.0843}{J} = \qty{84.3}{mJ}$. Điểm đánh dấu ở \qty{0.5}{s} cho $\theta = 0{,}17^\circ$, và $h = \qty{1.000}{m} \times (1 - \cos 0{,}17^\circ)$ nhỏ hơn \qty{0.01}{mm}. Vậy $U_g$ nhỏ hơn \qty{0.1}{mJ}, và tổng là \qty{84.3}{mJ}.

*Độ bất định.* Hiệu hai điểm đánh dấu có thể lệch khoảng $\sqrt2 \times \qty{1.5}{mm} = \qty{2.1}{mm}$. Trên \qty{0.2}{s}, điều đó cho $\pm\qty{0.011}{m/s}$ ở $v$. Thay đổi nhỏ $\delta v$ làm $K$ thay đổi khoảng $m v\,\delta v = \qty{0.150}{kg} \times \qty{1.06}{m/s} \times \qty{0.011}{m/s} = \qty{1.7}{mJ}$. Vậy tổng ở \qty{0.5}{s} là $\qty{84.3}{mJ} \pm \qty{1.7}{mJ}$.

Đơn vị: kilôgam nhân mét bình phương trên giây bình phương cho jun.

Kiểm tra: tổng thấp hơn \qty{88.7}{mJ} lúc thả \qty{4.4}{mJ}, lớn hơn độ bất định của nó. Phần cuối của mục này cho thấy vì sao: bước \qty{0.2}{s} làm $K$ ở đáy thấp đi khoảng 3 phần trăm.
:::

Tua tới các điểm quay lui ở phía thả tay cho mười một hàng của bảng. Ở mỗi điểm đó, quả nặng đứng yên trong chốc lát, nên năng lượng của nó hoàn toàn là $U_g$. Mỗi năng lượng là $m\,\const{g}\,h$ với độ cao đã làm tròn trong hàng.

| $n$ | $t$ (s) | $\theta$ (độ) | $h$ (mm) | $E$ (mJ) |
| --- | --- | --- | --- | --- |
| 0 | 0,00 | 20,0 | 60,3 | 88,7 |
| 1 | 2,00 | 19,8 | 59,1 | 87,0 |
| 2 | 4,02 | 19,5 | 57,4 | 84,4 |
| 3 | 6,02 | 19,4 | 56,8 | 83,5 |
| 4 | 8,02 | 19,3 | 56,2 | 82,7 |
| 5 | 10,03 | 19,0 | 54,5 | 80,2 |
| 6 | 12,03 | 18,9 | 53,9 | 79,3 |
| 7 | 14,05 | 18,5 | 51,7 | 76,0 |
| 8 | 16,05 | 18,5 | 51,7 | 76,0 |
| 9 | 18,05 | 18,4 | 51,1 | 75,2 |
| 10 | 20,07 | 18,1 | 49,5 | 72,8 |

Ở đây $n$ đếm số dao động toàn phần kể từ lúc thả. @fig:cen-lab-loss vẽ năng lượng ở các điểm quay lui theo $n$. Các điểm nằm gần một đường thẳng, giảm \qty{1.55}{mJ} sau mỗi lần dao động.

::: figure fig:cen-lab-loss {fig=s15-04-lab-loss width=0.9}
Năng lượng của con lắc ở các điểm quay lui theo số dao động toàn phần $n$ (số đọc mô phỏng). Thanh sai số là \qty{0.8}{mJ}. Đường thẳng là đường khớp nhất qua các điểm. Đường bắt đầu ở \qty{88.3}{mJ} và giảm \qty{1.55}{mJ} sau mỗi lần dao động. Trục thẳng đứng bắt đầu từ \qty{70}{mJ}.
:::

::: example ex:cen-lab-loss (Năng lượng mất đi trong mỗi lần dao động)
Tìm năng lượng mất đi trung bình trong mỗi lần dao động, và lực trung bình lấy đi năng lượng đó.

Dữ kiện: $E = \qty{88.7}{mJ}$ ở 20,0° và $E = \qty{72.8}{mJ}$ ở 18,1°, mười lần dao động sau đó; $L = \qty{1.000}{m}$; $m = \qty{0.150}{kg}$.

Ước lượng: khoảng \qty{16}{mJ} trong mười lần dao động, nên mỗi lần mất ít hơn \qty{2}{mJ} một chút.

*Năng lượng mất đi.* $(\qty{88.7}{mJ} - \qty{72.8}{mJ}) / 10 = \qty{1.59}{mJ}$ trong mỗi lần dao động.

*Đường đi.* Trong một dao động toàn phần, quả nặng đi ra rồi về ở cả hai phía. Quãng đường là bốn biên độ dọc theo cung. Biên độ trung bình là $(20{,}0^\circ + 18{,}1^\circ)/2 = 19{,}05^\circ$, nên đường đi là $4 \times (19{,}05^\circ / 360^\circ) \times 2\pi \times \qty{1.000}{m} = \qty{1.330}{m}$.

*Lực.* Như với lực ma sát ở @sec:cen-friction, năng lượng bị lấy đi bằng lực nhân đường đi. Vậy lực trung bình là $F = \qty{1.59}{mJ} / \qty{1.330}{m} = \qty{1.20}{mN}$. Trọng lượng của quả nặng là $\qty{0.150}{kg} \times \const{g} = \qty{1.4715}{N}$, nên lực này bằng 0,0008 trọng lượng.

Đơn vị: milijun trên mét cho miliniutơn.

Kiểm tra: đường thẳng ở @fig:cen-lab-loss cho \qty{1.55}{mJ} mỗi lần dao động, gần với \qty{1.59}{mJ}. Máy tính đã lấy năng lượng mất đi trung bình \qty{1.61}{mJ} trong mỗi lần của mười lần dao động này.
:::

## Bài thực hành cho thấy điều gì

Qua một lần dao động, tổng $K + U_g$ giữ gần như cùng một giá trị. Trong khi đó, $K$ và $U_g$ đều đi từ không tới khoảng \qty{88}{mJ} rồi trở lại. Động năng đạt cực đại mỗi khi quả nặng qua đáy, nên đạt cực đại hai lần trong mỗi dao động toàn phần. Đây là con lắc của @sec:cen-pendulum, và các số đọc ủng hộ định luật bảo toàn cơ năng (@law:cen-mechanical) qua một lần dao động.

Tuy nhiên, qua mười lần dao động, năng lượng ở các điểm quay lui giảm từ \qty{88.7}{mJ} xuống \qty{72.8}{mJ}, khoảng 18 phần trăm. Không khí cản quả nặng và sợi dây, sợi dây bị uốn ở điểm treo, và điểm treo cọ xát. Những tác động này biến phần cơ năng mất đi thành nhiệt năng của không khí, sợi dây và giá treo, như @sec:cen-friction nói. Lực trung bình lấy đi năng lượng nhỏ hơn một phần nghìn trọng lượng. Mỗi lần dao động, lực này lấy đi khoảng 2 phần trăm năng lượng. Lượng mất mát đó ẩn trong độ phân tán của một hàng.

Độ lớn của độ phân tán giải thích cách bài thực hành đo năng lượng mất đi. Điểm đánh dấu lệch \qty{1.5}{mm} làm góc thay đổi khoảng 0,09°. Ở điểm quay lui, điều đó làm $U_g$ thay đổi khoảng \qty{0.8}{mJ}, tức thanh sai số ở @fig:cen-lab-loss. Ở đáy, cùng độ phân tán đó cho $\pm\qty{0.011}{m/s}$ ở tốc độ và $\pm\qty{1.7}{mJ}$ ở $K$. Vậy các điểm quay lui cho số đọc tốt hơn. Mười lần dao động cho năng lượng mất đi \qty{15.9}{mJ}, khoảng hai mươi lần sai số của một điểm.

Bước \qty{0.2}{s} còn gây ra sai số hệ thống, làm mọi số đọc ở đáy lệch theo cùng một kiểu. Trong thời gian đó, quả nặng đi dọc cung khoảng một phần mười dao động, và chậm lại ở hai bên đáy. Khi đó tốc độ trung bình trong bước thấp hơn tốc độ ở đáy khoảng 1,6 phần trăm. Vậy $K$ ra thấp đi khoảng 3,2 phần trăm. Vì thế tổng hơi lõm xuống mỗi khi quả nặng qua đáy, như ở @fig:cen-lab-plot. Bước ngắn hơn làm sai số này nhỏ đi nhưng độ phân tán lớn lên. Lí do là cùng sai số của các điểm đánh dấu khi đó bị chia cho khoảng thời gian ngắn hơn.

Tốc độ khung hình cũng quan trọng. Ở 60 khung hình mỗi giây, quả nặng ở đáy đi khoảng \qty{18}{mm} giữa hai khung hình. Khi đó ảnh bị nhòe và khó bấm chuột. Ở 240 khung hình mỗi giây, quả nặng đi khoảng \qty{4.5}{mm}, và hình rõ nét hơn. Điện thoại không nhìn vuông góc với mặt phẳng dao động sẽ thấy dao động hẹp hơn thực tế. Khi đó mọi góc đều ra quá nhỏ, nhưng tỉ lệ năng lượng mất đi trong mỗi lần dao động thay đổi ít.

::: check chk:cen-track-lab
1. Vì sao bài thực hành đọc năng lượng mất đi ở các điểm quay lui mà không đọc ở đáy dao động?
2. Quả nặng \qty{0.150}{kg} trên sợi dây dài \qty{1.000}{m} dao động ra tới 15,0°. Mười lần dao động sau, quả nặng chỉ ra tới 14,0°. Tìm năng lượng mất đi trung bình trong mỗi lần dao động.
3. Trong mỗi dao động toàn phần, động năng của quả nặng đạt cực đại mấy lần? Nêu lí do.
4. Vì sao tốc độ tính từ hai điểm đánh dấu cách nhau \qty{0.2}{s} lại ra thấp ở đáy dao động?
5. Năng lượng mà con lắc mất đi đi đâu?
:::
