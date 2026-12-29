---
title: Bản mặt song song, độ sâu và lăng kính
source: content/E3-optics/02-reflection-refraction/04-rfr-plates-prisms.md
source_hash: "9f064517"
translator: agent
reviewed_by: ""
---

Nước trong hồ bơi mà bạn nhìn vào sâu bao nhiêu? Định luật Snell tại một mặt phẳng trả lời câu hỏi này. Nó cũng giải thích vì sao cửa kính không làm cảnh vật lệch đi còn lăng kính lại làm nó quay đi. Bạn có thể tự kiểm tra từng câu trả lời ở nhà.

## Độ sâu biểu kiến

Hãy bắt đầu với hồ bơi. Nhìn thẳng xuống hồ. Điểm $P$ ở đáy, tại độ sâu $d$, gửi tia sáng lên mắt. Các tia tới được mắt rời mặt nước gần pháp tuyến và bị bẻ ra xa pháp tuyến ở mặt nước (@fig:rfr-depth). Kéo dài ngược lại, chúng gặp nhau tại điểm $P'$ phía trên $P$. Mắt thấy đáy hồ ở $P'$, tại **độ sâu biểu kiến** $d'$.

::: figure fig:rfr-depth {fig=e3-02-depth width=0.75}
Độ sâu biểu kiến. Tia từ điểm $P$ ở độ sâu $d$ rời mặt nước tại điểm cách điểm ngay trên $P$ một khoảng ngang $x$. Góc của nó là $\theta_2$ trong nước và $\theta_1$ trong không khí. Kéo dài ngược lại (nét đứt), nó gặp đường thẳng đứng qua $P$ tại $P'$, ở độ sâu $d' = x/\tan\theta_1$. Các góc được vẽ lớn hơn so với tia tới mắt đặt ngay phía trên.
:::

Để tìm $d'$, hãy dùng khoảng cách $x$ tại đó tia trong hình rời mặt nước. Nhìn từ trong nước, $x = d\tan\theta_2$; kéo dài ngược từ không khí, $x = d'\tan\theta_1$. Vậy
$$ d' = d\,\frac{\tan\theta_2}{\tan\theta_1} . $$
Các tia tới mắt đặt ngay phía trên hợp với pháp tuyến các góc nhỏ, và khi đó mỗi tang gần bằng sin của nó. Lúc này định luật Snell, $\sin\theta_1 = n\sin\theta_2$, cho
$$ d' = \frac{d}{n} . $$ {#eq:rfr-apparent-depth}
Hồ bơi sâu \qty{2.0}{m} nhìn từ trên xuống chỉ sâu $2{,}0/1{,}333 = \qty{1.50}{m}$. Vì thế người nhảy xuống làn nước trong thường thấy nó sâu hơn họ tưởng. Nhìn xiên, đáy hồ còn có vẻ cao hơn nữa. Nhìn dưới góc $45^\circ$ so với phương thẳng đứng, đáy của chính hồ đó có vẻ sâu chưa tới \qty{1.3}{m}. Vì thế đầu xa của hồ bơi trông nông, và ống hút ở @fig:rfr-straw trông như bị gập.

::: example ex:rfr-coin (Đồng xu trong cốc)
Hãy trả lời câu hỏi của @fig:rfr-predict. Lòng cốc sâu \qty{8.0}{cm} và rộng \qty{8.0}{cm}. Mắt nhìn sát qua miệng cốc phía gần, dưới góc $45^\circ$ so với phương thẳng đứng. Đồng xu có đường kính \qty{1.8}{cm}, tâm cách thành gần \qty{6.0}{cm}. Cốc được rót đầy nước tới miệng.

*Ước lượng.* Tia từ mắt sượt qua miệng cốc bị bẻ lại gần pháp tuyến trong nước. Vì vậy nó gặp đáy trước khi tới góc phía xa. Nếu điểm gặp lùi vào vài xentimét, đồng xu sẽ lộ ra.

*Lời giải.* Hãy đi ngược theo tia từ mắt, qua miệng cốc rồi vào nước. Trong nước, góc của nó so với phương thẳng đứng là $\theta_2 = 32{,}0^\circ$, như trong @ex:rfr-water-45. Nó gặp đáy tại $8{,}0 \times \tan 32{,}0^\circ = \qty{5.0}{cm}$ tính từ thành gần. Giờ đây mọi điểm của đáy ở ngoài khoảng \qty{5.0}{cm} tính từ thành gần đều gửi được tia sáng qua miệng cốc tới mắt. Đồng xu trải từ 5,1 tới \qty{6.9}{cm}, nên toàn bộ đồng xu lộ ra.

*Kiểm tra.* Không có nước, tia gặp đáy tại \qty{8.0}{cm}, ở góc phía xa. Vậy nước làm lộ ra phần đáy từ 5,0 tới \qty{8.0}{cm}. Đồng xu cũng có vẻ được nâng lên, theo @eq:rfr-apparent-depth. Bạn có dự đoán đúng không?
:::

## Độ dịch qua bản mặt song song

Cả ngày bạn nhìn qua cửa kính, và thế giới phía sau chẳng có vẻ gì bị bẻ cong. Lí do nằm ở hai mặt của tấm kính. Tia sáng đi qua tấm kính phẳng bị bẻ lại gần pháp tuyến ở mặt thứ nhất. Ở mặt thứ hai, nó bị bẻ ra xa pháp tuyến đúng một góc như thế. Quy tắc các lớp của @sec:rfr-snell cho biết vì sao: $n\sin\theta$ như nhau trong không khí ở cả hai phía. Vì vậy tia ló đi theo hướng ban đầu, nhưng bị dịch sang một bên (@fig:rfr-plate). Trong tấm kính, tia đi quãng $t/\cos\theta_2$, và đường đi của nó lệch góc $\theta_1 - \theta_2$ so với đường của tia tới. Vậy độ dịch ngang là
$$ s = t\,\frac{\sin(\theta_1 - \theta_2)}{\cos\theta_2} , $$ {#eq:rfr-plate}
trong đó $t$ là độ dày của bản.

::: figure fig:rfr-plate {fig=e3-02-plate width=0.8}
Độ dịch của tia sáng qua bản thủy tinh dày $t$. Tia ló song song với tia tới, dịch ngang một đoạn $s$. Bên trong bản, tia đi quãng $t/\cos\theta_2$ và lệch góc $\theta_1 - \theta_2$ so với đường kéo dài của tia tới (chấm chấm).
:::

Với cửa kính dày \qty{4.0}{mm}, $n = 1{,}52$, và tia tới dưới góc $45^\circ$, $\sin\theta_2 = 0{,}7071/1{,}52$ cho $\theta_2 = 27{,}7^\circ$, và
$$ s = 4.0 \times \frac{\sin 17.3^\circ}{\cos 27.7^\circ} = \qty{1.34}{mm} . $$
Mọi tia từ một vật ở xa đều bị dịch như nhau. Vì vậy cửa kính dịch cả cảnh vật sang ngang khoảng một milimét, và bạn không nhận ra. Khối thủy tinh dày đặt trên trang sách thì khác. Nó làm dịch các dòng chữ mà bạn nhìn xiên qua nó, và nâng chúng lên theo @eq:rfr-apparent-depth (@exr:rfr-block).

## Lăng kính

Giờ hãy nghiêng mặt thứ hai của bản. Kết quả là lăng kính, một khối thủy tinh có hai mặt phẳng hợp với nhau góc chiết quang $A$. Hai lần bẻ cong không còn bù trừ nhau. Cả hai đều quay tia sáng về cùng một phía, về phía đáy lăng kính (@fig:rfr-prism). Góc giữa tia ló và tia tới là góc lệch $\delta$.

::: figure fig:rfr-prism {fig=e3-02-prism width=0.8}
Tia sáng qua lăng kính có góc chiết quang $A$. Nó gặp mặt thứ nhất dưới góc $\theta_1$ và đi tiếp trong thủy tinh dưới góc $\theta_2$. Nó gặp mặt thứ hai dưới góc $\theta_3$ và ló ra dưới góc $\theta_4$. Các pháp tuyến (nét đứt) hợp với nhau góc $180^\circ - A$, nên $\theta_2 + \theta_3 = A$. Tia bị quay về phía đáy một góc lệch $\delta$.
:::

Góc lệch là tổng của hai lần quay. Ở mặt thứ nhất, tia quay góc $\theta_1 - \theta_2$, và ở mặt thứ hai quay góc $\theta_4 - \theta_3$. Hai pháp tuyến và tia bên trong tạo thành một tam giác, và các góc của nó cho $\theta_2 + \theta_3 = A$. Vậy tổng góc quay là
$$ \delta = \theta_1 + \theta_4 - A . $$ {#eq:rfr-deviation}
Với định luật Snell ở mỗi mặt, $\sin\theta_1 = n\sin\theta_2$ và $\sin\theta_4 = n\sin\theta_3$, góc lệch chỉ còn là hàm của $\theta_1$. @fig:rfr-deviation vẽ nó cho lăng kính thủy tinh $60^\circ$. Góc lệch lớn khi góc tới nhỏ và cả khi góc tới lớn. Ở giữa, nó có một giá trị nhỏ nhất.

::: figure fig:rfr-deviation {fig=e3-02-deviation width=0.75 interactive=rfr-prism}
Góc lệch $\delta$ của lăng kính thủy tinh với $A = 60^\circ$ và $n = 1{,}52$ theo góc tới $\theta_1$. Dưới $\theta_1 = 29{,}4^\circ$, ánh sáng không ló ra ở mặt thứ hai. Góc lệch nhỏ nhất, $38{,}9^\circ$, tại $\theta_1 = 49{,}5^\circ$, khi tia đi qua lăng kính đối xứng. Trong hình động, hãy xoay lăng kính và xem góc lệch đi qua giá trị nhỏ nhất của nó.
:::

Giá trị nhỏ nhất xảy ra khi tia đi qua lăng kính đối xứng, với $\theta_1 = \theta_4$ và $\theta_2 = \theta_3 = A/2$. Lí do là đường đi của tia sáng đảo ngược được. Nếu góc lệch nhỏ nhất xảy ra ở một góc có $\theta_1 \ne \theta_4$, tia đảo ngược, đi vào dưới góc $\theta_4$, sẽ có cùng góc lệch. Khi đó đường cong có hai điểm thấp nhất, nhưng nó chỉ có một. Với đường đi đối xứng, @eq:rfr-deviation cho $\theta_1 = (A + \delta_\mathrm{m})/2$, và định luật Snell ở mặt thứ nhất cho
$$ n = \frac{\sin\big((A + \delta_\mathrm{m})/2\big)}{\sin(A/2)} . $$ {#eq:rfr-min-deviation}
Góc lệch nhỏ nhất $\delta_\mathrm{m}$ được gọi là **góc lệch cực tiểu**.

::: example ex:rfr-prism-60 (Lăng kính thủy tinh 60 độ)
Tìm góc lệch cực tiểu của lăng kính thủy tinh có $A = 60^\circ$ và $n = 1{,}52$, và góc tới ứng với nó.

*Ước lượng.* Với lăng kính mỏng, góc lệch khoảng $(n - 1)A = 31^\circ$. Lăng kính $60^\circ$ không mỏng, và sin tăng chậm hơn góc, nên góc lệch lớn hơn thế một chút.

*Lời giải.* Với đường đi đối xứng, $\theta_2 = A/2 = 30^\circ$, nên $\sin\theta_1 = 1{,}52 \times 0{,}5 = 0{,}760$ và $\theta_1 = 49{,}46^\circ$. Theo @eq:rfr-deviation với $\theta_4 = \theta_1$, $\delta_\mathrm{m} = 2 \times 49{,}46^\circ - 60^\circ = 38{,}9^\circ$.

*Kiểm tra.* Thay $\delta_\mathrm{m}$ trở lại @eq:rfr-min-deviation: $\sin(49{,}5^\circ)/\sin(30^\circ) = 0{,}760/0{,}500 = 1{,}52$.
:::

Cực tiểu có ích trong phòng thí nghiệm. Tại cực tiểu, đường cong nằm ngang, nên sai số nhỏ của góc tới không làm góc lệch thay đổi. Nhờ đó nó là cách tốt nhất để đo chiết suất. Máy quang phổ xoay lăng kính cho tới khi ảnh của khe dừng lại rồi quay ngược. Khi đó máy đọc $\delta_\mathrm{m}$ chính xác tới một phút cung. Với lăng kính của @ex:rfr-prism-60, một phút cung làm $n$ thay đổi $1{,}9 \times 10^{-4}$. Vì thế chiết suất được xác định tới khoảng hai đơn vị ở chữ số thập phân thứ tư. Newton và sau này Fraunhofer đã đo chiết suất theo cách này. Họ cũng thấy chiết suất của thủy tinh với ánh sáng lam lớn hơn một chút so với ánh sáng đỏ. Vì vậy lăng kính làm lệch ánh sáng lam nhiều hơn ánh sáng đỏ, và nó tách ánh sáng trắng thành các màu. Chương 13 giải thích vì sao (@sec:lim-dispersion), và Chương 12 so sánh lăng kính với cách tử (@mis:grt-prism).

::: check chk:rfr-plates-prisms
1. Đồng xu nằm ở đáy cốc nước sâu \qty{12}{cm}. Nhìn thẳng từ trên xuống, nó có vẻ sâu bao nhiêu?
2. Con cá ở dưới mặt nước \qty{1.0}{m} nhìn thẳng lên một con chim ở trên mặt nước \qty{2.0}{m}. Với con cá, con chim có vẻ ở cao bao nhiêu trên mặt nước?
3. Tia sáng gặp bản thủy tinh theo phương pháp tuyến. Tìm độ dịch của nó.
4. Lăng kính $60^\circ$ có $\delta_\mathrm{m} = 37{,}2^\circ$. Tìm chiết suất của nó.
5. Vì sao cực tiểu của góc lệch là điểm tốt nhất để đo chiết suất?
:::
