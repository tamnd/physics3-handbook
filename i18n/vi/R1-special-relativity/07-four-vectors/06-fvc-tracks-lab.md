---
title: "Thực hành: động lượng từ các vết trong buồng bọt"
source: content/R1-special-relativity/07-four-vectors/06-fvc-tracks-lab.md
source_hash: "26d7f97d"
translator: agent
reviewed_by: ""
---

Một hạt mang điện đi qua buồng bọt để lại trong chất lỏng một dãy bọt nhỏ, và một máy ảnh chụp lại dãy bọt đó. Từ trường uốn dãy bọt thành một cung tròn. Bán kính của cung cho động lượng của hạt, nên một cây thước đặt trên ảnh chụp đo được động lượng. Trong bài thực hành này, bạn đo các vết trên những ảnh chụp ở CERN năm 1972 đã được công bố cho trường học.

## Bán kính của một vết

Lực từ tác dụng lên điện tích $q$ là $q\,\mathbf{u} \times \mathbf{B}$. Lực này luôn vuông góc với vận tốc, nên nó không sinh công. Năng lượng của hạt giữ nguyên, kéo theo tốc độ và $\gamma_u$ cũng giữ nguyên. Lực chỉ làm quay động lượng $\mathbf{p} = \gamma_u m \mathbf{u}$, với tốc độ biến thiên $d\mathbf{p}/dt = q\,\mathbf{u} \times \mathbf{B}$. Với vận tốc vuông góc với từ trường, độ lớn của tốc độ biến thiên này là $quB$. Một vectơ có độ dài $p$ không đổi quay với tốc độ góc $\omega$ thì biến thiên với tốc độ $p\omega$, nên $\omega = quB/p$. Hạt chạy trên một đường tròn bán kính $r = u/\omega$:

$$
r = \frac{p}{qB} .
$$ {#eq:fvc-track}

Bán kính đo $p = \gamma_u m u$, chứ không phải $mu$. Với một điện tích nguyên tố, khi $p$ tính bằng GeV/$c$, $B$ bằng tesla và $r$ bằng mét, @eq:fvc-track trở thành $p = 0{,}2998\,Br$. Thừa số 0,2998 là $c$ tính theo đơn vị $10^9$ m/s.

Trên ảnh chụp, một vết hiếm khi là cả một đường tròn. Lấy hai điểm trên cung, cách nhau một dây cung độ dài $L$, rồi đo mũi tên $s$ của cung, tức khoảng cách lớn nhất giữa cung và dây cung. Tâm đường tròn cách trung điểm của dây cung một khoảng $r - s$, và cách đầu mút của dây cung một khoảng $r$. Theo định lí Pythagoras, $(r - s)^2 + (L/2)^2 = r^2$. Khai triển bình phương, giản ước $r^2$ rồi chia cho $2s$:

$$
r = \frac{L^2}{8s} + \frac{s}{2} .
$$ {#eq:fvc-sagitta}

Hình (a) của @fig:fvc-tracks vẽ tam giác vuông này. Hình (b) vẽ ba vết của bài thực hành đúng tỉ lệ. Một vết có động lượng $\qty{24}{GeV}/c$ trông như thẳng, một vết có $\qty{0.46}{GeV}/c$ cong thành một cung rộng, còn một vết có $\qty{28.5}{MeV}/c$ khép lại thành một vòng tròn nhỏ.

::: figure fig:fvc-tracks {fig=r1-07-tracks width=1 interactive=fvc-track}
(a) Một cung bán kính $r$ và một dây cung độ dài $L$. Mũi tên $s$ đi từ trung điểm của dây cung tới cung, còn tâm nằm dưới trung điểm một khoảng $r - s$. Hai đường nét đứt và nửa dây cung tạo thành một tam giác vuông có các cạnh $r - s$, $L/2$ và $r$. (b) Buồng bọt 2 m của CERN, cao \qty{0.6}{m}, trong từ trường \qty{1.7}{T} hướng ra khỏi trang, vẽ đúng tỉ lệ theo mét. Một proton $p$ của chùm tia, có động lượng $\qty{24}{GeV}/c$, đi vào từ bên trái trên một đường tròn bán kính \qty{47}{m}. Một photon $\gamma$, vẽ nét đứt vì nó không để lại vết, biến thành một positron $e^+$ và một electron $e^-$. Positron, có động lượng $\qty{0.46}{GeV}/c$, cong xuống trên một đường tròn bán kính \qty{0.9}{m}. Electron, có động lượng $\qty{28.5}{MeV}/c$, cuộn lên trên một đường tròn bán kính \qty{5.6}{cm}.
:::

::: lab lab:fvc-tracks (Động lượng từ các vết trong buồng bọt) {kind=data data=cern-bubble-1972}
*Dụng cụ.* Phiếu học tập miễn phí "Bubble chamber pictures" của CERN [@woithe2018], in đúng kích thước hoặc mở trên màn hình. Một cây thước có vạch milimét, một bút chì nhọn và một máy tính bỏ túi.

*Dữ liệu.* Các ảnh được chụp trong buồng bọt 2 m của CERN ngày 10 tháng 8 năm 1972. Buồng chứa hiđrô lỏng ở \qty{26}{K} trong từ trường \qty{1.7}{T}, và các proton có động lượng $\qty{24}{GeV}/c$ đi vào buồng từ bên trái. Bộ dữ liệu `cern-bubble-1972` chứa các số liệu này và các phép đo trong lời giải của phiếu học tập.

*Các bước.*

1. Mở ảnh của Activity 3 ở trang 6 của phiếu học tập. Một photon đã tạo ra một electron và một positron gần đường xoắn ốc màu xanh lam phía trên. Vết xanh lam phía trên là electron, vết xanh lam phía dưới là positron.
2. Đo độ dài của các vết chùm tia thẳng dài nhất trên bản in của bạn. Phiếu học tập coi độ dài đó là \qty{2}{m} của buồng. Chia 2 m cho độ dài đo được để có tỉ lệ.
3. Đo bán kính của vòng đầu tiên trong đường xoắn ốc của electron, ở chỗ nó bắt đầu.
4. Trên vết của positron, đánh dấu hai điểm cách nhau xa nhất có thể. Đo dây cung $L$ giữa chúng và mũi tên $s$ ở giữa.
5. Nhân mỗi độ dài với tỉ lệ. Tìm bán kính của mỗi vết bằng @eq:fvc-sagitta khi cần, và động lượng bằng @eq:fvc-track.
6. Tìm năng lượng của mỗi hạt bằng @eq:fvc-energy-momentum, hệ số Lorentz của nó, và tốc độ mà công thức $p = mu$ sẽ cho.
7. Lặp lại các bước 3 và 4 hai lần nữa, tại những điểm khác của các vết, và lấy độ phân tán của các kết quả làm độ bất định của chúng.
:::

## Cái gì được đo và cái gì được tính

Cây thước đo các độ dài trên giấy. Tỉ lệ biến chúng thành các độ dài trong buồng, và @eq:fvc-track biến các độ dài đó thành động lượng. Mọi bước sau cây thước đều là tính toán.

::: example ex:fvc-electron-track (Electron của phiếu học tập)
*Bài toán.* Lời giải của phiếu học tập cho bán kính vết của electron là \qty{3.5}{mm} trên một bản in mà các vết chùm tia dài \qty{12.5}{cm} [@woithe2018]. Tìm bán kính trong buồng, động lượng, năng lượng và hệ số Lorentz của electron, biết năng lượng nghỉ của nó là \qty{0.511}{MeV}.

*Lời giải.* Tỉ lệ là $2/0{,}125 = 16$, nên bán kính là $16 \times 3{,}5 = \qty{56}{mm}$. Theo @eq:fvc-track, động lượng là $0{,}2998 \times 1{,}7 \times 0{,}056 = \qty{0.02854}{GeV}/c$, tức $\qty{28.5}{MeV}/c$. Năng lượng là $\sqrt{28{,}54^2 + 0{,}511^2} = \qty{28.545}{MeV}$, và $\gamma = 28{,}545/0{,}511 = 55{,}9$.

*Kiểm tra.* Phiếu học tập cho khoảng $\qty{28}{MeV}/c$, với $c$ làm tròn thành $3 \times 10^8$ m/s và bước cuối được làm tròn. Nếu $p = mu$, electron sẽ chuyển động với tốc độ $u = p/m = 28{,}54/0{,}511 = 55{,}9$ lần tốc độ ánh sáng.
:::

Vậy động lượng làm cong vết là $\gamma_u m u$, và electron chuyển động với tốc độ bằng $1 - 1/(2 \times 55{,}9^2) = 0{,}99984$ lần $c$. Vết của positron thẳng hơn nhiều. Đọc ảnh với cùng tỉ lệ cho một dây cung khoảng \qty{0.38}{m} và một mũi tên khoảng \qty{2.0}{cm}, nên $r = 0{,}38^2/(8 \times 0{,}020) + 0{,}010 = \qty{0.91}{m}$, và $p = 0{,}2998 \times 1{,}7 \times 0{,}91 = \qty{0.46}{GeV}/c$. Giá trị của bạn có thể lệch hàng chục phần trăm.

Sai số lớn, và phần lớn sai số không nằm ở cây thước. Trên bản in, mũi tên của vết positron chỉ khoảng \qty{1.3}{mm}, nên một sai số \qty{0.3}{mm} ở đó làm bán kính thay đổi một phần tư. Tỉ lệ dựa trên giả định rằng các vết dài nhất trải hết chiều dài buồng, và mọi động lượng đều tỉ lệ theo nó. Một vết chúi về phía máy ảnh hoặc ra xa máy ảnh chỉ cho phần động lượng vuông góc với từ trường, nên động lượng toàn phần lớn hơn giá trị bạn đọc được. Electron còn mất năng lượng trong chất lỏng, nên đường xoắn ốc của nó cuộn dần vào trong, và chỉ vòng đầu tiên cho động lượng lúc ban đầu.

Các proton của chùm tia cho thấy giới hạn của phương pháp. Bán kính của chúng là $24/(0{,}2998 \times 1{,}7) = \qty{47}{m}$, và trên \qty{2}{m} của buồng, mũi tên là $2^2/(8 \times 47) = \qty{0.0106}{m}$, khoảng \qty{1.1}{cm} và chưa tới một milimét trên bản in. Vì thế các vết chùm tia trông như thẳng. Các máy dò lớn như ATLAS uốn các vết trên quãng đường vài mét, để một mũi tên chỉ bằng một phần của milimét vẫn cho động lượng hàng trăm GeV/$c$.

::: check chk:fvc-tracks-lab
1. Hai vết trong cùng một buồng có bán kính \qty{0.1}{m} và \qty{1}{m}. Hạt nào có động lượng lớn hơn, và lớn hơn bao nhiêu lần?
2. Vì sao từ trường không làm thay đổi tốc độ của hạt?
3. Trong từ trường \qty{1.7}{T}, một vết có động lượng $\qty{1}{GeV}/c$ có bán kính bằng bao nhiêu?
:::
