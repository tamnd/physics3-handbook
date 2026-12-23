---
title: Camera
source: content/E3-optics/04-instruments/05-opi-camera.md
source_hash: "4c74d2cd"
translator: agent
reviewed_by: ""
---

Sau camera không có mắt, nên ống kính phải tạo ảnh thật trên cảm biến, như ở @sec:lns-images. Ống kính còn phải cho vào lượng ánh sáng vừa đủ và chọn những khoảng cách trông rõ nét. Cả hai việc đều do một lỗ mở bên trong ống kính điều khiển, và mục này theo dõi lỗ mở ấy.

## Lỗ chắn và các đồng tử

Mỗi ống kính camera có một màn chắn gồm nhiều lá mỏng xếp thành vòng, mở rộng ra và khép lại được. Màn chắn này là lỗ chắn của ống kính (@sec:opi-telescope), như mống mắt đối với mắt. Trong ống kính gồm nhiều thấu kính, màn chắn nằm giữa các thấu kính. Nhìn từ phía trước, bạn thấy nó qua các thấu kính đứng trước nó, và ảnh này là đồng tử vào. Mọi ánh sáng tới cảm biến đều đi qua đồng tử vào. Vì vậy đường kính $D$ của đồng tử vào quyết định bề rộng mọi chùm tia (@fig:opi-stops). Ảnh của cùng lỗ chắn ấy nhìn từ cảm biến là đồng tử ra, như ở kính thiên văn.

::: figure fig:opi-stops {fig=e3-04-stops width=1}
(a) Ống kính camera lấy nét vào cảnh ở xa, không theo tỉ lệ. Màn chắn bên trong ống kính là lỗ chắn. Nhìn từ phía trước, ảnh của màn chắn là đồng tử vào, đường kính $D$. Mỗi chùm song song từ cảnh lấp đầy đồng tử vào. Chùm ấy hội tụ tại một điểm trên cảm biến, cách ống kính khoảng $f$. (b) Màn chắn nhìn từ phía trước ở f/2 và f/4. Ở f/4 lỗ mở hẹp bằng một nửa, nên chỉ cho vào một phần tư ánh sáng.
:::

## Số f

Xét cảnh ở xa. Một mảng của cảnh có kích thước góc nhỏ $\theta$ cho ảnh rộng $f\theta$ trên cảm biến. Diện tích của ảnh trên cảm biến tăng theo $f^2$. Ánh sáng mà ống kính thu từ mảng đó tăng theo diện tích đồng tử vào, tức theo $D^2$. Vậy độ rọi năng lượng trên cảm biến tỉ lệ với $D^2/f^2$. Tỉ số
$$ N = \frac{f}{D} $$ {#eq:opi-f-number}
là **số f** của ống kính. Nó được viết là f/$N$, nên f/2 nghĩa là $N = 2$, tức lỗ mở rộng bằng nửa tiêu cự. Hai ống kính có cùng số f cho cùng độ rọi năng lượng trên cảm biến, dù lớn hay nhỏ. Ống kính điện thoại \qty{4.25}{mm} ở f/1,8 và ống kính lớn \qty{50}{mm} ở f/1,8 đưa cùng lượng ánh sáng tới mỗi milimét vuông. Số f nhỏ nghĩa là lỗ mở rộng.

Cảm biến cộng dồn ánh sáng trong lúc màn trập mở, suốt thời gian phơi sáng $t$. Năng lượng mà cảm biến nhận trên mỗi đơn vị diện tích là độ phơi sáng $H$. Độ rọi năng lượng tỉ lệ với $1/N^2$, nên
$$ H \propto \frac{t}{N^2} . $$ {#eq:opi-exposure}
Bức ảnh cần độ phơi sáng gần như nhau dưới mọi ánh sáng. Vì vậy cảnh tối hơn cần thời gian dài hơn hoặc số f nhỏ hơn.

Vì sao các số trên vòng chỉnh của ống kính là 1,4; 2; 2,8 và 4, mà không là 1, 2, 3 và 4? Mỗi bước làm diện tích lỗ mở giảm một nửa, nên chia $D$ cho $\sqrt{2}$ và nhân $N$ với $\sqrt{2} \approx 1{,}4$. Một bước như thế gọi là một nấc. Người chụp ảnh làm tròn các số, nên dãy số là 1; 1,4; 2; 2,8; 4; 5,6; 8; 11; 16 (@fig:opi-f-stops). Các thời gian phơi sáng thường dùng cũng giảm một nửa sau mỗi bước, như 1/125, 1/250 và 1/500 giây. Khi đó một nấc trên vòng chỉnh và một bước thời gian bù trừ nhau.

::: figure fig:opi-f-stops {fig=e3-04-f-stops width=1}
Các lỗ mở của ống kính có $f = \qty{50}{mm}$ ở các nấc nguyên từ f/1,4 tới f/16, vẽ theo tỉ lệ. Số dưới mỗi lỗ mở là đường kính $D$ của lỗ ấy. Mỗi lỗ mở cho vào một nửa ánh sáng của lỗ đứng trước, nên f/16 chỉ cho vào $1/128$ ánh sáng của f/1,4.
:::

::: example ex:opi-exposure (Độ phơi sáng ở f/2 và f/4)
Ảnh chụp con phố lúc chạng vạng cần thời gian phơi sáng \qty{2.0}{ms} ở f/2, camera hiện là 1/500. Tìm thời gian cho cùng độ phơi sáng ở f/4 và ở f/2,8.

*Ước lượng.* Ở f/4 lỗ mở hẹp bằng một nửa và chỉ cho vào một phần tư ánh sáng. Vậy thời gian tăng bốn lần, lên khoảng \qty{8}{ms}.

*Lời giải.* Theo @eq:opi-exposure, $t/N^2$ giữ nguyên, nên $t = \qty{2.0}{ms} \times (4/2)^2 = \qty{8.0}{ms}$, camera hiện là 1/125. Ở f/2,8, $t = \qty{2.0}{ms} \times (2{,}8/2)^2 = \qty{3.9}{ms}$, và camera dùng 1/250, tức \qty{4.0}{ms}.

*Kiểm tra.* Từ f/2 tới f/4 là hai nấc, và mỗi nấc làm thời gian tăng gấp đôi, từ \qty{2.0}{ms} lên \qty{4.0}{ms} rồi lên \qty{8.0}{ms}.
:::

Phần lớn điện thoại có lỗ mở cố định, gần f/1,8. Chúng điều chỉnh độ phơi sáng bằng thời gian và bằng độ khuếch đại của cảm biến. Độ khuếch đại nhân cả tín hiệu lẫn nhiễu.

## Độ sâu trường ảnh

Ống kính lấy nét ở khoảng cách $s_\mathrm{o}$ chỉ cho ảnh rõ nét của khoảng cách đó. Điểm ở khoảng cách khác $s$ cho ảnh ở trước hoặc sau cảm biến. Khi đó nón ánh sáng từ điểm ấy cắt cảm biến theo một đĩa nhỏ, gọi là đĩa nhòe (@fig:opi-dof). Gọi $s_\mathrm{i}$ và $s'_\mathrm{i}$ là hai khoảng cách ảnh. Nón rộng $D$ ở ống kính, và hai tam giác đồng dạng cho đường kính của đĩa, $b = D|s_\mathrm{i} - s'_\mathrm{i}|/s'_\mathrm{i}$. Với các khoảng cách lớn hơn $f$ nhiều, cả hai khoảng cách ảnh đều gần bằng $f$. Khi đó công thức thấu kính mỏng cho $s_\mathrm{i} - s'_\mathrm{i} \approx f^2(1/s_\mathrm{o} - 1/s)$. Với $D = f/N$,
$$ b = \frac{f^2}{N} \left| \frac{1}{s} - \frac{1}{s_\mathrm{o}} \right| . $$ {#eq:opi-blur}

::: figure fig:opi-dof {fig=e3-04-dof width=1}
Độ sâu trường ảnh, không theo tỉ lệ. Ống kính lấy nét vào điểm ở $s_\mathrm{o}$, và ảnh của điểm này nằm trên cảm biến. Điểm gần hơn cho ảnh ở sau cảm biến, còn điểm xa hơn cho ảnh ở trước cảm biến. Nón ánh sáng của chúng cắt cảm biến theo các đĩa nhòe đường kính $b$. Lỗ mở nhỏ hơn làm các nón hẹp lại và các đĩa nhỏ đi.
:::

Đĩa nhòe nhỏ hơn một đường kính $b_\mathrm{c}$ nào đó trông như một điểm trên ảnh. Đĩa lớn nhất như thế là vòng tròn nhòe. Một quy tắc thường dùng lấy đường chéo của cảm biến chia cho 1500. Khi đó, ảnh in xem từ khoảng cách bằng đường chéo của ảnh cho thấy đĩa ấy dưới góc khoảng $2'$ ở mắt. Mọi khoảng cách có $b \le b_\mathrm{c}$ đều trông rõ nét. Miền khoảng cách này là **độ sâu trường ảnh**, và theo @eq:opi-blur, nó là
$$ \left| \frac{1}{s} - \frac{1}{s_\mathrm{o}} \right| \le \frac{N b_\mathrm{c}}{f^2} . $$ {#eq:opi-dof}
Tính theo điôp, vùng rõ nét là một dải có bề rộng cố định quanh $1/s_\mathrm{o}$. Số f lớn hơn làm dải rộng ra, nên người chụp ảnh khép màn chắn để có thêm phần cảnh rõ nét.

Khi mép xa của dải chạm tới $1/s = 0$, mọi thứ tới tận vô cực đều trông rõ nét. Điều này xảy ra khi ống kính lấy nét ở khoảng cách siêu tiêu
$$ s_\mathrm{H} = \frac{f^2}{N b_\mathrm{c}} , $$ {#eq:opi-hyperfocal}
và khi đó vùng rõ nét trải từ $s_\mathrm{H}/2$ tới vô cực.

## Camera điện thoại

Ống kính của điện thoại rất nhỏ. Bài thực hành ở @sec:lns-torch-lab tìm được $f = \qty{4.25}{mm}$ và cảm biến có đường chéo \qty{7.1}{mm}, nên $b_\mathrm{c} = 7{,}1/1500 = \qty{4.7}{\micro m}$. Camera lớn có cảm biến cỡ khung phim, đường chéo \qty{43.3}{mm}, có $b_\mathrm{c} = \qty{29}{\micro m}$. Ống kính \qty{26}{mm} cho camera này cùng thị trường như điện thoại.

::: example ex:opi-dof (Điện thoại so với camera lớn)
Điện thoại có $f = \qty{4.25}{mm}$ và camera lớn có $f = \qty{26}{mm}$ đều chụp ở f/1,8 và lấy nét vào khuôn mặt cách \qty{2.0}{m}. Vòng tròn nhòe của chúng là \qty{4.7}{\micro m} và \qty{29}{\micro m}. Tìm độ sâu trường ảnh của mỗi máy.

*Ước lượng.* Cảm biến lớn lớn hơn khoảng sáu lần, và cả $f$ lẫn $b_\mathrm{c}$ đều tăng sáu lần. Vậy $N b_\mathrm{c}/f^2$ của camera lớn nhỏ hơn khoảng sáu lần, và vùng rõ nét tính theo điôp cũng vậy.

*Lời giải.* Với điện thoại, $N b_\mathrm{c}/f^2 = 1{,}8 \times 4{,}7 \times 10^{-6}/(4{,}25 \times 10^{-3})^2 = 0{,}47\ \mathrm{m}^{-1}$. Theo @eq:opi-dof, $1/s$ trải từ $0{,}50 - 0{,}47 = 0{,}03\ \mathrm{m}^{-1}$ tới $0{,}97\ \mathrm{m}^{-1}$. Vậy vùng rõ nét trải từ \qty{1.03}{m} tới khoảng \qty{33}{m}. Với camera lớn, $N b_\mathrm{c}/f^2 = 1{,}8 \times 29 \times 10^{-6}/(26 \times 10^{-3})^2 = 0{,}077\ \mathrm{m}^{-1}$. Khi đó $1/s$ trải từ $0{,}423$ tới $0{,}577\ \mathrm{m}^{-1}$, và vùng rõ nét trải từ \qty{1.73}{m} tới \qty{2.36}{m}.

*Kiểm tra.* Tỉ số bề rộng hai dải là $0{,}47/0{,}077 = 6{,}1$, bằng tỉ số hai đường chéo, $43{,}3/7{,}1 = 6{,}1$.
:::

Vậy điện thoại giữ rõ nét cả khuôn mặt lẫn phần lớn căn phòng phía sau. Còn camera lớn làm nhòe bức tường sau khuôn mặt. Chế độ chân dung của điện thoại làm nhòe hậu cảnh bằng phần mềm, dựa trên bản đồ các khoảng cách. Theo @eq:opi-hyperfocal, điện thoại có $s_\mathrm{H} = 1/0{,}47 = \qty{2.1}{m}$. Khi lấy nét ở đó, nó cho mọi thứ từ \qty{1.1}{m} tới vô cực đều rõ nét. Vì vậy nó hiếm khi phải lấy nét để chụp cảnh ở xa.

::: check chk:opi-camera
1. Một ống kính có $f = \qty{35}{mm}$ và đồng tử vào rộng \qty{10}{mm}. Tìm số f của ống kính.
2. Một bức ảnh cần \qty{16}{ms} ở f/8. Tìm thời gian ở f/4.
3. f/2 hay f/16 cho vào nhiều ánh sáng hơn, và hơn bao nhiêu nấc?
4. Một ống kính lấy nét ở \qty{4.0}{m}, và $N b_\mathrm{c}/f^2 = 0{,}10\ \mathrm{m}^{-1}$. Tìm độ sâu trường ảnh.
:::
