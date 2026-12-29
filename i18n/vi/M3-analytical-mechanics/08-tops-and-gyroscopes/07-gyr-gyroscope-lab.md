---
title: "Thực hành: con quay hồi chuyển đồ chơi"
source: content/M3-analytical-mechanics/08-tops-and-gyroscopes/07-gyr-gyroscope-lab.md
source_hash: "f08c0ccc"
translator: agent:m1ch12
reviewed_by: ""
---

Con quay hồi chuyển đồ chơi là một rôto nặng trong một khung nhẹ, được làm quay bằng một sợi dây. Đặt một đầu trục của nó lên đỉnh tháp đỡ, giữ trục nằm ngang, và nó đi vòng quanh tháp thay vì rơi. Theo @eq:gyr-level, trục nằm ngang tuế sai với tốc độ đúng bằng

$$ \Omega = \frac{mgl}{I_3\omega_3} , $$

không cần hiệu chỉnh nào cho sự gật hay cho sự tự quay chậm. Ma sát làm rôto chậm dần trong một lần chạy, nên tuế sai nhanh dần. Bài thực hành này đo sự tự quay và tuế sai cùng lúc trong suốt một lần chạy, rồi vẽ $\Omega$ theo $1/\omega_3$. Lí thuyết nói rằng các điểm nằm trên một đường thẳng qua gốc với hệ số góc $mgl/I_3$. Khi đó hệ số góc cho $I_3$, mômen quán tính của rôto, đại lượng mà bạn không cân được.

## Sự tự quay đọc từ tiếng ù

Rôto của đồ chơi không bao giờ cân bằng hoàn toàn. Khối tâm của nó lệch khỏi trục một chút, nên mỗi vòng nó lắc khung một lần, và các ổ trục kêu lách cách. Rôto ù ở tần số quay $f$ của nó và ở các bội $2f$, $3f$, v.v. Phổ của âm thanh cho thấy một dãy đỉnh hẹp, cách nhau $f$ (@exr:gyr-hum). Sự tự quay 25 đến 80 vòng mỗi giây cho tiếng ù 25 đến \qty{80}{Hz}, một nốt trầm. Micrô nhỏ của điện thoại nghe kém các nốt trầm, nên đỉnh thấp nhất có thể yếu hơn đỉnh thứ hai, hoặc mất hẳn. Hãy đọc $f$ từ khoảng cách giữa các đỉnh, không phải từ đỉnh thấp nhất.

Hãy kiểm tra tiếng ù một lần bằng một đoạn phim. Nhiều điện thoại quay phim chậm ở 240 khung hình mỗi giây. Chấm một chấm sơn lên rôto và quay phim nó gần cuối một lần chạy, ở 20 đến 30 vòng mỗi giây, khi một vòng kéo dài 8 đến 12 khung hình. Đếm số khung hình của mười vòng. Ở tốc độ tự quay cao hơn, chấm sơn đi quá xa giữa hai khung hình nên không theo dõi được.

## Điều có thể chờ đợi ở một đồ chơi

Lấy một đồ chơi \qty{60}{g}, khối tâm cách mũi trục $l = \qty{3.5}{cm}$. Rôto \qty{40}{g} bán kính \qty{3.5}{cm} của nó có vào khoảng $I_3 = \tfrac12 m_\mathrm{r}R^2 = \qty{2.4e-5}{kg m^2}$, và mômen quán tính của nó quanh mũi, vuông góc với trục, vào khoảng $I_1 = \qty{9.6e-5}{kg m^2}$. Khi đó $mgl = \qty{0.0206}{J}$ và $mgl/I_3 = \qty{858}{s^-2}$. Bảng cho chu kì $T = 2\pi/\Omega$ của một vòng quanh tháp ở một số tốc độ tự quay, và độ chúc của trục nằm ngang được thả không vận tốc đầu, theo quy tắc của @ex:gyr-let-go.

| Tự quay (vòng mỗi giây) | $\Omega$ (\unit{rad/s}) | $T$ (\unit{s}) | Độ chúc khi thả |
|---|---|---|---|
| 80 | 1,71 | 3,68 | $1{,}6^\circ$ |
| 60 | 2,28 | 2,76 | $2{,}8^\circ$ |
| 40 | 3,41 | 1,84 | $6{,}2^\circ$ |
| 30 | 4,55 | 1,38 | $11^\circ$ |
| 25 | 5,46 | 1,15 | $16^\circ$ |

Sự gật của đồ chơi quay nhanh thì nhanh, $I_3\omega_3/(2\pi I_1) = 20$ lần mỗi giây ở 80 vòng, và nhỏ. Ma sát ở mũi trục làm nó tắt dần trong vài giây. Khi sự tự quay giảm, độ chúc mà một cú va nhẹ có thể gây ra tăng như $1/\omega_3^2$, và dưới khoảng 25 vòng mỗi giây trục võng xuống và gật thấy rõ. Hãy kết thúc bản ghi ở đó.

::: figure fig:gyr-lab {fig=m3-08-lab width=0.8}
Bố trí thí nghiệm, nhìn từ bên cạnh. Một con quay hồi chuyển đồ chơi tựa một đầu trục nằm ngang lên đỉnh tháp đỡ, tại O. Khối tâm C của nó cách O một khoảng $l = \qty{3.5}{cm}$. Trọng lực $mg$ đặt tại C, rôto tự quay với $\omega_3$, và trục đi vòng quanh đường thẳng đứng qua O với tốc độ $\Omega$. Một điện thoại trên giá quay phim các vòng từ trên xuống, và một điện thoại thứ hai đặt cạnh tháp ghi tiếng ù.
:::

::: lab lab:gyr-toy-gyroscope (Con quay hồi chuyển đồ chơi) {kind=home kit=extras}
*Mục tiêu.* Đo sự tự quay và tốc độ tuế sai của một con quay hồi chuyển đồ chơi trong suốt một lần chạy, khi sự tự quay của nó tắt dần. Chỉ ra rằng $\Omega$ tỉ lệ với $1/\omega_3$, và tìm mômen quán tính $I_3$ của rôto từ hệ số góc.

*Dụng cụ.* Một con quay hồi chuyển đồ chơi cùng tháp đỡ và sợi dây kéo. Hai điện thoại, một chiếc có ứng dụng miễn phí phyphox [@staacks2018], và một cái giá hoặc một chồng sách để giữ một chiếc phía trên tháp. Một cái cân nhà bếp, một cái thước, một lưỡi dao hoặc một cây bút chì để đặt con quay hồi chuyển cân bằng trên đó. Một máy tính có bảng tính, hoặc Python với numpy. Một trình sửa âm thanh miễn phí, như Audacity, sẽ có ích.

*Các bước.*

1. Cân con quay hồi chuyển để tìm $m$. Đặt nó cân bằng ngang qua một lưỡi dao, rôto đứng yên, trục nằm ngang, và đánh dấu điểm cân bằng, tức khối tâm của nó. Đo $l$ từ điểm ấy đến mũi trục tựa trên tháp.
2. Đặt tháp trên một mặt bàn cứng. Đặt điện thoại thứ nhất lên giá, cao hơn tháp \qty{30}{cm} hoặc hơn, nhìn xuống, và bắt đầu quay phim. Đặt một cái thước trên bàn dưới tháp làm mốc cho các vòng.
3. Đặt điện thoại thứ hai trên bàn, cách tháp \qty{20}{cm}, micrô hướng về phía tháp. Mở Audio Spectrum trong phyphox, hoặc ghi âm bằng bất kì ứng dụng ghi âm nào, để sau đó tìm phổ của âm thanh.
4. Kéo dây cho rôto quay mạnh hết mức. Đặt mũi trục lên tháp, giữ trục nằm ngang, rồi thả nhẹ tay. Giữ yên lặng, và để nó chạy cho đến khi trục võng xuống rõ rệt. Dừng cả hai bản ghi.
5. Từ đoạn phim, đọc các thời điểm $t_k$ khi trục đi qua phía trên cái thước, luôn theo cùng một chiều. Chu kì của vòng $k$ là $T_k = t_{k} - t_{k-1}$, và $\Omega_k = 2\pi/T_k$ tại thời điểm giữa.
6. Từ âm thanh, tìm tốc độ tự quay $f$ tại thời điểm giữa của mỗi vòng. Trong Audacity, chọn nửa giây âm thanh quanh thời điểm ấy và vẽ phổ của nó. Lấy $f$ là khoảng cách trung bình giữa các đỉnh, và $\omega_3 = 2\pi f$. Trong phyphox, cứ vài giây đọc các đỉnh trực tiếp một lần và ghi lại thời điểm.
7. Vẽ $\Omega_k$ theo $1/\omega_3$. Khớp một đường thẳng qua gốc, $\Omega = s/\omega_3$, và tìm $I_3 = mgl/s$. So sánh với $\tfrac12 m_\mathrm{r}R^2$ của riêng rôto, nếu bạn biết khối lượng và bán kính của nó.
8. Gần cuối lần chạy thứ hai, quay phim rôto từ bên cạnh ở 240 khung hình mỗi giây, và đếm số khung hình của mười vòng. So sánh với tốc độ tự quay đọc từ tiếng ù tại thời điểm ấy.

::: safety
Rôto quay nhanh có thể làm đau ngón tay và cuốn tóc, và con quay hồi chuyển rơi khỏi tháp có thể lăn khỏi bàn. Giữ mặt bàn trống và tháp ở xa mép bàn. Kéo dây thẳng ra khỏi trục, tránh xa mặt bạn và những người khác. Đừng hãm rôto bằng ngón tay; hãy để nó tự chạy chậm dần, hoặc ấn nhẹ nó lên một miếng vải.
:::
:::

## Một lần chạy sẽ cho thấy gì

::: figure fig:gyr-lab-run {fig=m3-08-lab-run width=1}
Một lần chạy của đồ chơi trong mục này, được tính như điện thoại sẽ ghi, với sai số \qty{0.03}{s} ở mỗi thời điểm và $1\%$ ở mỗi tốc độ tự quay. Rôto bắt đầu ở 80 vòng mỗi giây và chậm đi theo thừa số $\mathrm{e}$ sau mỗi \qty{50}{s}, và bản ghi dừng ở 25 vòng. (a) Tốc độ tự quay ở giữa mỗi vòng, và chu kì của mỗi vòng, theo thời gian. (b) $\Omega$ theo $1/\omega_3$, với đường thẳng khớp qua gốc, hệ số góc \qty{857.0(59)}{s^-2}, và đường $mgl/I_3 = \qty{858.1}{s^-2}$ của mô hình.
:::

Một lần chạy khoảng một phút cho chừng ba mươi vòng quanh tháp. Trong lần chạy tính bằng máy của @fig:gyr-lab-run, trục đi 29 vòng trong \qty{57.1}{s}, và chu kì giảm từ \qty{3.55}{s} xuống \qty{1.19}{s} khi tốc độ tự quay giảm còn một phần ba. Các điểm ở hình (b) nằm trên một đường thẳng qua gốc, và hệ số góc của nó cho
$$ I_3 = \frac{mgl}{s} = \frac{\qty{0.020594}{J}}{\qty{857.0(59)}{s^-2}} = \qty{2.403(17)e-5}{kg m^2} , $$
so với \qty{2.400e-5}{kg m^2} trong mô hình. Phần lớn sai số đến từ thời điểm của các vòng nhanh ở cuối, khi \qty{0.03}{s} là $2{,}5\%$ của một chu kì.

Trục chìm dần trong suốt một lần chạy. Ma sát ở mũi trục chống lại tuế sai, và mômen lực của nó làm $\mathbf{L}$ quay xuống, kéo theo trục. Một độ võng nhỏ ít làm thay đổi tốc độ: ở độ nghiêng $\delta$ dưới phương nằm ngang, nghiệm chậm của @eq:gyr-two-rates khác $mgl/(I_3\omega_3)$ một phần $I_1\,mgl\sin\delta/(I_3\omega_3)^2$, bằng $0{,}4\%$ với $\delta = 10^\circ$ ở 60 vòng mỗi giây. Nhưng một đồ chơi có trục chìm xa, hoặc có khung chạm vào tháp, không còn theo quy tắc. Hãy bỏ các vòng mà trục đã võng hơn khoảng $10^\circ$. Các điểm phân tán quanh một đường thẳng qua gốc, nhưng nhiều hơn trong @fig:gyr-lab-run, là do tiếng ù: hãy chọn một đoạn âm thanh dài hơn để lấy phổ, và đọc nhiều đỉnh hơn.

Mômen $\tfrac12 m_\mathrm{r}R^2$ của một đĩa đồng chất là cận dưới cho phần lớn các rôto đồ chơi, vốn có khối lượng dồn ở một vành nặng. Một phép khớp cho $I_3$ cao hơn giá trị ấy vài chục phần trăm không phải là lỗi. Phép khớp đo rôto của chính đồ chơi của bạn.

::: check chk:gyr-lab
1. Trục của một đồ chơi ở 40 vòng mỗi giây đã võng $10^\circ$ dưới phương nằm ngang. Tốc độ tuế sai của nó khác $mgl/(I_3\omega_3)$ bao nhiêu phần?
2. Phổ của tiếng ù có các đỉnh ở 104, 156 và \qty{208}{Hz}, và không có gì bên dưới. Tốc độ tự quay là bao nhiêu, và vì sao không có đỉnh ở \qty{52}{Hz}?
3. Trong một lần chạy, rôto chậm đi nhanh gấp đôi so với một lần chạy khác. Hệ số góc của phép khớp có nên thay đổi không?
:::
