---
title: Kính thiên văn
source: content/E3-optics/04-instruments/04-opi-telescope.md
source_hash: "ccc5d17d"
translator: agent
reviewed_by: ""
---

Kính thiên văn quan sát những vật ở xa tới mức các tia của chúng tới song song. Nó không thể đưa vật lại gần mắt như kính lúp. Thay vào đó, nó biến mỗi chùm song song thành một chùm song song khác, nghiêng một góc lớn hơn.

## Kính thiên văn khúc xạ

Vật kính của kính thiên văn khúc xạ là thấu kính có tiêu cự dài $f_\mathrm{o}$. Nó tạo ảnh thật của vật ở xa trên mặt phẳng tiêu (@fig:opi-telescope). Thị kính có tiêu cự $f_\mathrm{e}$, và mặt phẳng tiêu trước cũng nằm ở chỗ đó. Vì vậy hai thấu kính cách nhau $f_\mathrm{o} + f_\mathrm{e}$. Khi ngắm chừng ở vô cực như thế, ảnh cuối cùng ở vô cực.

::: figure fig:opi-telescope {fig=e3-04-telescope width=1}
Kính thiên văn khúc xạ ngắm chừng ở vô cực, không theo tỉ lệ. Chùm song song từ một điểm ở xa, nghiêng góc $\theta$, hội tụ trên mặt phẳng tiêu chung, cách trục $f_\mathrm{o}\theta$. Thị kính lại đưa chùm ló ra song song, dưới góc lớn hơn $\theta'$ ở phía bên kia trục. Mọi chùm đều đi qua ảnh của vật kính do thị kính tạo ra, tức đồng tử ra $E$.
:::

Chùm tia từ một ngôi sao nghiêng góc nhỏ $\theta$ so với trục hội tụ tại độ cao $f_\mathrm{o}\theta$ trên mặt phẳng tiêu. Điểm đó cũng nằm trên mặt phẳng tiêu của thị kính, nên các tia từ nó ló ra khỏi thị kính song song. Tia qua tâm thị kính cho góc của chúng, $f_\mathrm{o}\theta/f_\mathrm{e}$, ở phía bên kia trục. Không có kính thiên văn, mắt thấy ngôi sao dưới góc $\theta$, nên góc này thay cho $\theta_0$ trong @eq:opi-angular. Với dấu cho hai phía của trục, số bội giác là
$$ M_\mathrm{A} = \frac{\theta'}{\theta} = -\frac{f_\mathrm{o}}{f_\mathrm{e}} . $$ {#eq:opi-telescope}
Dấu trừ cho biết ảnh bị lộn ngược. Điều này không quan trọng khi quan sát bầu trời.

Các ma trận tia ở @sec:lns-matrices cho cùng kết quả chỉ trong một dòng. Ánh sáng gặp vật kính, khoảng trống $f_\mathrm{o} + f_\mathrm{e}$ và thị kính, nên
$$ \mathsf{M} = \mathsf{L}(f_\mathrm{e})\,\mathsf{T}(f_\mathrm{o} + f_\mathrm{e})\,\mathsf{L}(f_\mathrm{o}) = \begin{pmatrix} -f_\mathrm{e}/f_\mathrm{o} & f_\mathrm{o} + f_\mathrm{e} \\ 0 & -f_\mathrm{o}/f_\mathrm{e} \end{pmatrix} . $$ {#eq:opi-telescope-matrix}
Phần tử $M_{21} = 0$ nghĩa là hệ không có tiêu cự. Tia song song đi vào thì tia song song đi ra, nên hệ là vô tiêu. Phần tử $M_{22} = -f_\mathrm{o}/f_\mathrm{e}$ biến mỗi góc thành góc mới, đúng như @eq:opi-telescope.

::: example ex:opi-telescope (Kính thiên văn 900 mm và 10 mm)
Một kính thiên văn khúc xạ nhỏ có vật kính tiêu cự \qty{900}{mm}. Tìm số bội giác với thị kính \qty{10}{mm}. Gần lúc xung đối, Sao Mộc có kích thước góc $47''$, tức 47 giây góc. Trong kính, Sao Mộc trông lớn bao nhiêu, và ống kính dài bao nhiêu?

*Ước lượng.* $900/10 \approx 100$, nên Sao Mộc tăng lên khoảng $4700''$, tức khoảng $80'$, lớn hơn Mặt Trăng tròn.

*Lời giải.* @eq:opi-telescope cho $M_\mathrm{A} = -900/10 = -90$. Sao Mộc có kích thước góc $47'' \times 90 = 4230''$, tức $70{,}5'$. Con số này lớn hơn hai lần Mặt Trăng tròn, vốn có kích thước góc $31'$. Hai thấu kính cách nhau $900 + 10 = \qty{910}{mm}$. Với thị kính \qty{25}{mm}, $M_\mathrm{A} = -36$, và Sao Mộc có kích thước góc $28'$, như ở @fig:opi-opening.

*Kiểm tra.* Từ @eq:opi-telescope-matrix, $M_{22} = 1 - (f_\mathrm{o} + f_\mathrm{e})/f_\mathrm{e} = 1 - 910/10 = -90$.
:::

## Đồng tử ra

Vành của vật kính giới hạn bề rộng của mọi chùm đi qua kính thiên văn. Lỗ giới hạn các chùm tia trong một hệ quang học là **lỗ chắn** của hệ. Ở mắt, đó là mống mắt, còn ở kính thiên văn, đó là vành vật kính. Thị kính tạo ảnh thật của vật kính ở sau thị kính một chút. Ảnh này của lỗ chắn là **đồng tử ra**, và mọi chùm đi qua vật kính cũng đi qua nó. Mắt nên đặt ở đâu? Đồng tử của mắt nên đặt ở đồng tử ra, nơi nó đón được mọi chùm.

Vật kính ở trước thị kính $f_\mathrm{o} + f_\mathrm{e}$. Vì vậy công thức thấu kính mỏng đặt đồng tử ra ở sau thị kính một khoảng $f_\mathrm{e}(f_\mathrm{o} + f_\mathrm{e})/f_\mathrm{o}$, lớn hơn $f_\mathrm{e}$ một chút. Số phóng đại của ảnh này là $-f_\mathrm{e}/f_\mathrm{o}$, tức phần tử $M_{11}$ của @eq:opi-telescope-matrix. Vậy vật kính đường kính $D$ có đồng tử ra với đường kính
$$ D_\mathrm{ep} = \frac{D f_\mathrm{e}}{f_\mathrm{o}} = \frac{D}{|M_\mathrm{A}|} . $$ {#eq:opi-exit-pupil}
Kính thiên văn khúc xạ ở @ex:opi-telescope, với $D = \qty{70}{mm}$ và $M_\mathrm{A} = -90$, có đồng tử ra rộng \qty{0.78}{mm}, ở sau thị kính \qty{10.1}{mm}.

Đồng tử ra mang toàn bộ ánh sáng mà vật kính thu được. Khi nó không rộng hơn đồng tử của mắt, toàn bộ ánh sáng ấy đi vào mắt. Chương 4 của A1 tìm các ngôi sao mờ mà ánh sáng này cho thấy.

::: example ex:opi-binoculars (Đồng tử ra của ống nhòm 7 × 50)
Ống nhòm ghi $7 \times 50$ phóng đại 7 lần và có vật kính rộng \qty{50}{mm}. Tìm đồng tử ra. So sánh nó với đồng tử của mắt ban ngày, khoảng \qty{3}{mm}, và ban đêm, khoảng \qty{7}{mm}.

*Ước lượng.* $50/7 \approx 7$, nên đồng tử ra rộng khoảng \qty{7}{mm}.

*Lời giải.* @eq:opi-exit-pupil cho $D_\mathrm{ep} = 50/7 = \qty{7.1}{mm}$. Ban đêm, đồng tử của người trẻ mở tới khoảng \qty{7}{mm}, nên gần như mọi ánh sáng từ vật kính đều vào mắt. Ban ngày, đồng tử rộng \qty{3}{mm} và chỉ nhận $(3/7{,}1)^2 = 18$ phần trăm mỗi chùm. Khi đó đồng tử của mắt trở thành lỗ chắn. Ống nhòm này được làm cho lúc chạng vạng.

*Kiểm tra.* Ban ngày, mắt chỉ dùng phần giữa của mỗi vật kính, rộng $7 \times \qty{3}{mm} = \qty{21}{mm}$. Vậy ống nhòm ghi $7 \times 21$ cũng cho thấy như vậy vào ban ngày.
:::

## Thị trường

**Thị trường** là góc của khung cảnh mà bạn thấy qua một dụng cụ. Ở kính thiên văn, thị trường rộng bao nhiêu? Một vòng đặt trên mặt phẳng tiêu của thị kính, gọi là lỗ chắn trường, cắt bỏ phần rìa của ảnh. Thị kính cho thấy vòng này dưới một góc cố định, gọi là thị trường biểu kiến, thường vào khoảng $50^\circ$. Các góc trên bầu trời nhỏ hơn $|M_\mathrm{A}|$ lần. Vậy thị trường thật xấp xỉ bằng thị trường biểu kiến chia cho $|M_\mathrm{A}|$. Với $M_\mathrm{A} = -90$, nó vào khoảng $0{,}56^\circ$, lớn hơn Mặt Trăng tròn một chút. Ống nhòm phóng đại 7 lần cho thị trường khoảng $7^\circ$. Muốn tìm một vật, bạn bắt đầu với thị kính yếu và thị trường rộng.

## Kính thiên văn Galileo và kính thiên văn phản xạ

Galileo dùng thị kính phân kì, có tiêu cự âm $f_\mathrm{e}$ (@fig:opi-galileo). Nó đặt sau vật kính $f_\mathrm{o} + f_\mathrm{e}$, nên nó gặp các tia trước khi các tia tới ảnh. @eq:opi-telescope vẫn đúng, và $M_\mathrm{A} = -f_\mathrm{o}/f_\mathrm{e}$ giờ là số dương, nên ảnh cùng chiều với vật. Vật kính \qty{1000}{mm} và thị kính $-\qty{50}{mm}$ cho $M_\mathrm{A} = +20$ trong ống dài \qty{950}{mm}. Năm 1610, Galileo viết rằng kính tốt nhất của ông cho thấy các vật gần hơn trên ba mươi lần [@galilei1880].

::: figure fig:opi-galileo {fig=e3-04-galileo width=1}
Kính thiên văn Galileo, không theo tỉ lệ. Thị kính phân kì đặt trước ảnh $I$ mà vật kính lẽ ra tạo ra, cách ảnh đó $|f_\mathrm{e}|$. Các tia ló ra song song, dưới góc lớn hơn ở cùng phía của trục, nên ảnh cùng chiều với vật.
:::

Thị kính phân kì tạo ảnh ảo của vật kính, nằm bên trong ống kính. Vì vậy mắt không thể đặt ở đồng tử ra, và thị trường nhỏ. Ống nhòm xem hát vẫn dùng thiết kế này, vì nó ngắn và cho ảnh cùng chiều.

Gương cầu lõm có thể thay cho vật kính, với $f = R/2$, như trong kính thiên văn mà Newton chế tạo. Một gương phẳng nhỏ đặt nghiêng $45^\circ$ hắt ánh sáng ra qua thành ống, trước tiêu điểm, tới thị kính (@fig:opi-reflector). Ông mô tả kính này trong cuốn Opticks [@newton1704]. Gương phản xạ mọi màu dưới cùng một góc, nên không có sắc sai (@sec:lns-aberrations). Gương cũng có thể được đỡ trên toàn bộ mặt sau, còn thấu kính chỉ đỡ được ở vành. Vì vậy mọi kính thiên văn lớn đều là kính thiên văn phản xạ. Số bội giác của chúng vẫn là $-f_\mathrm{o}/f_\mathrm{e}$, với $f_\mathrm{o}$ là tiêu cự của gương.

::: figure fig:opi-reflector {fig=e3-04-reflector width=0.85}
Kính thiên văn phản xạ của Newton, không theo tỉ lệ. Gương cầu lõm ở đáy ống hắt ánh sáng song song về tiêu điểm. Gương phẳng nhỏ đặt nghiêng $45^\circ$ hắt ánh sáng ra qua thành ống. Thị kính quan sát ảnh tạo thành ở đó.
:::

::: check chk:opi-telescope
1. Một kính thiên văn có $f_\mathrm{o} = \qty{1200}{mm}$ và $f_\mathrm{e} = \qty{20}{mm}$. Tìm $M_\mathrm{A}$ và khoảng cách giữa hai thấu kính.
2. Vật kính rộng \qty{80}{mm}. Tìm đường kính của đồng tử ra.
3. Một kính thiên văn Galileo có $f_\mathrm{o} = \qty{400}{mm}$ và $f_\mathrm{e} = -\qty{40}{mm}$. Tìm $M_\mathrm{A}$ và chiều dài ống kính.
4. Một thị kính có thị trường biểu kiến $60^\circ$ và kính thiên văn phóng đại 30 lần. Tìm thị trường thật.
5. Vì sao vật kính của kính thiên văn cần đường kính lớn, còn thị kính cần tiêu cự ngắn?
:::
