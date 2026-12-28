---
title: "Thí nghiệm: quán tính của một chiếc điện thoại"
source: content/F4-mathematical-methods-for-physics-ii/12-tensors/07-tns-phone-lab.md
source_hash: "7c3bfaf4"
translator: agent
reviewed_by: ""
---

Chiếc điện thoại ở đầu chương có thể treo lên giá trong mười phút. Con quay hồi chuyển của chính nó đo thời gian các dao động xoắn, nên bài thí nghiệm chỉ cần mấy sợi chỉ, băng dính, một cây thước và một ống hút. Bài này kiểm tra khẳng định của @sec:tns-inertia: từ chu kì quanh cạnh dài, chu kì quanh cạnh ngắn và góc của đường chéo, quy tắc $I_{\hat{n}} = n_iI_{ij}n_j$ dự đoán được chu kì quanh đường chéo mà không cần thêm con số nào khác.

## Vì sao hai sợi chỉ cho ta mômen quán tính

Treo một vật khối lượng $m$ bằng hai sợi chỉ thẳng đứng dài $\ell$, cách nhau $d$, sao cho khối tâm của vật nằm chính giữa hai sợi. Mỗi sợi đỡ một nửa trọng lượng. Vặn vật một góc nhỏ $\phi$ quanh đường thẳng đứng qua tâm của nó (@fig:tns-bifilar). Đầu dưới của mỗi sợi chỉ, cách đường ấy $d/2$, dịch sang ngang một đoạn $(d/2)\phi$, và sợi chỉ nghiêng đi một góc $(d/2)\phi/\ell$. Lực căng của nó, $mg/2$, giờ có một thành phần nằm ngang $(mg/2)(d/2)\phi/\ell$, vuông góc với bán kính và ngược chiều vặn. Hai sợi chỉ cho mômen lực
$$ \tau = -2\times\frac{mg}{2}\,\frac{d\phi}{2\ell}\,\frac{d}{2} = -\frac{mgd^2}{4\ell}\,\phi . $$
Với $I\ddot{\phi} = \tau$, đây là phương trình của một lò xo, có tần số góc $\sqrt{mgd^2/(4I\ell)}$ và chu kì
$$ T = \frac{4\pi}{d}\sqrt{\frac{I\ell}{mg}} , \qquad I = \frac{mgd^2}{16\pi^2\ell}\,T^2 . $$ {#eq:tns-bifilar}
Đây là công thức ở đầu chương. Mômen quán tính quanh đường thẳng đứng tỉ lệ với bình phương chu kì.

::: figure fig:tns-bifilar {fig=f4-12-bifilar width=1}
Vì sao vật treo trên hai sợi chỉ xoắn trở lại. (a) Nhìn từ trên xuống: vật bị vặn một góc $\phi$ quanh đường thẳng đứng qua tâm. Đầu dưới của mỗi sợi chỉ, cách đường ấy $d/2$, đã dịch đi $(d/2)\phi$. (b) Nhìn từ bên cạnh, một sợi chỉ dài $\ell$, nghiêng một góc $(d/2)\phi/\ell$. Lực căng $mg/2$ của nó có một thành phần nằm ngang $(mg/2)(d/2)\phi/\ell$ (màu nhấn), kéo vật trở lại.
:::

Bài thí nghiệm còn dựa vào một bước nữa. Giữ nguyên hai sợi chỉ, khoảng cách giữa chúng và chiếc điện thoại. Khi đó $m$, $g$, $d$ và $\ell$ như nhau với mọi cách treo, và $I$ tỉ lệ với $T^2$ theo cùng một hệ số. Quy tắc cho đường chéo, $I_{\hat{n}} = I_1\cos^2\theta + I_2\sin^2\theta$, trở thành một quy tắc cho các chu kì:
$$ T_{\hat{n}}^2 = T_1^2\cos^2\theta + T_2^2\sin^2\theta . $$ {#eq:tns-lab-periods}
Phép kiểm tra không cần cân, cũng không cần thước dây, chỉ cần ba chu kì và góc $\theta$ giữa đường chéo và cạnh dài. Một tấm mỏng còn có $I_3 = I_1 + I_2$, nên phép kiểm tra thứ hai là $T_3^2 = T_1^2 + T_2^2$.

## Treo chiếc điện thoại

Hai sợi chỉ phải treo điện thoại sao cho đường mà nó xoắn quanh đúng là đường ta muốn. Điện thoại tự nằm yên với khối tâm ở ngay dưới trung điểm của hai chỗ buộc chỉ, nên hai chỗ ấy phải cách đều đường đó, mỗi bên \qty{3.0}{cm}. Mỗi cách treo có một cái bẫy riêng (@fig:tns-lab-setup).

Khi cạnh dài thẳng đứng, dán hai sợi chỉ vào đầu trên của điện thoại, mỗi sợi cách điểm giữa \qty{3.0}{cm}. Điện thoại rộng \qty{71.6}{mm}, nên mỗi mẩu băng dính nằm cách cạnh bên \qty{5.8}{mm}, ngay chỗ góc bo tròn. Hãy dán chỉ vào chính mặt đầu máy, ở giữa bề dày, chứ đừng dán vào mặt lưng. Dán ở mặt lưng, chỉ sẽ giữ điện thoại ở sau mặt phẳng giữa của nó \qty{3.9}{mm}, và máy sẽ treo nghiêng $3{,}0^\circ$. Độ nghiêng ấy kéo một chút $I_3$ vào và làm mômen quán tính tăng \qty{1.2}{\%}. Khi cạnh ngắn thẳng đứng, dán chỉ vào cạnh dài phía trên theo cùng cách. Khi nằm ngang, dán chỉ vào mặt lưng, mỗi bên tâm \qty{3.0}{cm} dọc theo cạnh dài.

Với đường chéo, hai sợi chỉ không giữ trực tiếp điện thoại được. Hai điểm trên hai cạnh gần góc, cùng độ cao và cách nhau \qty{6.0}{cm}, lại cách đường thẳng đứng \qty{1.1}{cm} và \qty{4.9}{cm}, chứ không phải mỗi điểm \qty{3.0}{cm}. Vì vậy hãy dán một đoạn ống hút dài \qty{7}{cm} ngang qua góc máy, điểm giữa ống ở ngay góc, ống vuông góc với đường chéo của mặt máy và nằm ở giữa bề dày, rồi buộc hai sợi chỉ vào ống, mỗi sợi cách góc \qty{3.0}{cm}. Khi đó điện thoại treo ở góc, với đường nối góc và khối tâm thẳng đứng. Với một hộp đồng chất, đường ấy là đường chéo, lệch $25{,}9^\circ$ so với cạnh dài. Ở một chiếc điện thoại thật, pin, camera và khung máy được đặt không đều, nên khối tâm lệch khỏi điểm giữa vài milimét, và đường ấy hơi lệch khỏi đường chéo. Bài thí nghiệm đo góc ấy chứ không tin vào cái hộp.

Ở đây góc quan trọng hơn ở bất cứ đâu. Gần một trục chính, một độ nghiêng nhỏ chỉ làm mômen quán tính thay đổi theo bình phương độ nghiêng: điện thoại treo với cạnh dài lệch $1{,}5^\circ$ khỏi phương thẳng đứng chỉ có mômen tăng \qty{0.2}{\%}. Gần đường chéo, mômen thay đổi tỉ lệ với độ nghiêng, mỗi radian một lượng $(I_2 - I_1)\sin 2\theta$, tức \qty{2.7}{\%} mômen cho mỗi độ. Chính điện thoại cho ta góc ấy. Đường thẳng đứng của dao động xoắn có thành phần $\cos\theta$ dọc theo cạnh dài và $\sin\theta$ dọc theo cạnh ngắn, và vận tốc góc cũng vậy. Con quay hồi chuyển đọc vận tốc góc quanh cạnh dài là trục $y$ và quanh cạnh ngắn là trục $x$ [@phyphox-sensors], nên tỉ số biên độ của hai dao động nó ghi được là $\tan\theta$, với cái hộp thì bằng $0{,}485$.

Ống hút và băng dính hầu như không thêm gì. Một ống hút dài \qty{21}{cm} nặng chừng nửa gam, nên đoạn ống cắt ra nặng khoảng \qty{0.17}{g}, có mômen quán tính \qty{6.9e-8}{kg m^2} đối với điểm giữa của nó, bằng \qty{0.06}{\%} mômen quán tính quanh đường chéo. Hai mẩu băng dính chừng \qty{0.1}{g}, cách đường thẳng đứng \qty{3.0}{cm}, thêm \qty{1.8e-7}{kg m^2}, bằng \qty{0.24}{\%} mômen quán tính nhỏ nhất.

::: figure fig:tns-lab-setup {fig=f4-12-lab-setup width=1}
Cách bố trí thí nghiệm. (a) Một cây thước đặt nằm trên giá, đè dưới mấy quyển sách, hai sợi chỉ buộc cách nhau \qty{6.0}{cm} và thả dài \qty{50}{cm} (vẽ ngắn hơn). Điện thoại treo với cạnh dài thẳng đứng, chỉ dán vào đầu trên của máy, mỗi bên điểm giữa \qty{3.0}{cm}. (b) Nhìn từ bên cạnh: chỉ dán ở giữa bề dày, nên điện thoại treo thẳng. (c) Với đường chéo, một đoạn ống hút dài \qty{7}{cm} dán ngang qua góc máy, vuông góc với đường chéo, hai sợi chỉ buộc vào ống, mỗi bên \qty{3.0}{cm}. Góc $\theta$ giữa cạnh dài và các sợi chỉ vào khoảng $26^\circ$. Các trục $x$ và $y$ của con quay hồi chuyển nằm dọc theo cạnh ngắn và cạnh dài.
:::

## Bài thí nghiệm

::: lab lab:tns-phone-inertia (Quán tính của một chiếc điện thoại) {kind=home kit=phone}
*Mục tiêu.* Đo chu kì dao động xoắn của một chiếc điện thoại treo trên hai sợi chỉ, quanh cạnh dài, quanh cạnh ngắn, quanh pháp tuyến của mặt máy và quanh đường chéo của mặt máy. Kiểm tra $T_3^2 = T_1^2 + T_2^2$, và kiểm tra quy tắc cho mômen quán tính quanh đường chéo, @eq:tns-lab-periods.

*Dụng cụ.* Một chiếc điện thoại có cài ứng dụng miễn phí phyphox [@staacks2018], đã tháo ốp. Chỉ bền, chẳng hạn chỉ khâu cúc, khoảng \qty{1.5}{m}. Băng dính trong. Một cây thước gỗ, hai quyển sách nặng và một cái giá hoặc mép bàn. Một ống hút nhựa. Một thước dây, và một cái gối hoặc cái giường để đỡ bên dưới điện thoại.

*Bố trí.* Buộc hai sợi chỉ vào thước, cách nhau \qty{6.0}{cm}, đo chính xác đến milimét, rồi đặt thước lên giá sao cho hai sợi chỉ thả xuống không chạm mép giá. Lấy sách đè thước lại. Đặt cái gối trên sàn, ngay dưới hai sợi chỉ. Trong phyphox, mở con quay hồi chuyển (tốc độ quay), mục này vẽ vận tốc góc quanh các trục $x$, $y$ và $z$ của điện thoại theo thời gian.

*Các bước.*

1. Trước khi bắt đầu, hãy ghi lại dự đoán của bạn cho chu kì quanh đường chéo, từ $T_1 = \qty{0.98}{s}$ và $T_2 = \qty{2.02}{s}$ ở đầu chương, hoặc từ phỏng đoán của riêng bạn.
2. Dán hai sợi chỉ vào đầu trên của điện thoại như trong @fig:tns-lab-setup, sao cho mỗi sợi dài \qty{50}{cm} tính từ thước đến chỗ dán. Hai độ dài phải khớp nhau trong vòng vài milimét. Nhìn từ phía trước và từ bên cạnh để chắc rằng cạnh dài treo thẳng đứng.
3. Bắt đầu ghi. Giữ đáy điện thoại giữa hai ngón tay, xoay nó khoảng $10^\circ$, tức một góc máy dịch đi chừng \qty{6}{mm}, rồi thả ra, đừng đẩy sang ngang. Nếu điện thoại còn đung đưa như con lắc, mất từ \qty{1.4}{s} đến \qty{1.5}{s} mỗi lần, hãy giữ nó lại và làm lại.
4. Ghi trong khoảng \qty{20}{s}. Trên đồ thị vận tốc góc quanh $y$, đọc thời điểm của đỉnh thứ nhất và đỉnh thứ mười một, rồi chia hiệu của chúng cho 10. Đó là $T_1$. Kiểm tra lại bằng đồng hồ bấm giây qua 10 dao động.
5. Treo điện thoại theo cạnh dài phía trên, và đọc $T_2$ từ vận tốc góc quanh $x$. Treo nó nằm ngang, lưng quay lên, và đọc $T_3$ từ vận tốc góc quanh $z$.
6. Dán ống hút ngang qua một góc máy và buộc hai sợi chỉ vào ống. Ghi như trước. Đọc $T_{\hat{n}}$ từ vận tốc góc quanh $y$, và đọc độ cao của vài đỉnh của vận tốc góc quanh $x$ và quanh $y$. Tỉ số của chúng là $\tan\theta$.
7. Tìm $\theta$, rồi dự đoán $T_{\hat{n}}$ từ $T_1$, $T_2$ của bạn và @eq:tns-lab-periods. So sánh nó với $T_{\hat{n}}$ đo được, và với trung bình $(T_1 + T_2)/2$.
8. So sánh $T_3^2$ với $T_1^2 + T_2^2$. Nếu có cân nhà bếp, hãy cân điện thoại rồi tìm $I_1$, $I_2$ và $I_3$ từ @eq:tns-bifilar.

::: safety
Dán mỗi sợi chỉ bằng hai mẩu băng dính bắt chéo nhau, và luôn để cái gối dưới điện thoại ở mọi bước. Đừng treo điện thoại đang sạc, và để chỉ xa tầm tay trẻ nhỏ.
:::
:::

## Kết quả nên thấy

Trang này không có bộ số liệu đo. Với hộp đồng chất ở đầu chương, các chu kì là \qty{0.983}{s}, \qty{2.017}{s}, \qty{2.239}{s} và, quanh đường chéo, \qty{1.248}{s}, còn con quay hồi chuyển cho vận tốc góc quanh $x$ bằng $0{,}485$ lần vận tốc góc quanh $y$ (@fig:tns-lab-expect). @eq:tns-lab-periods cho $\sqrt{0{,}8095\times 0{,}983^2 + 0{,}1905\times 2{,}017^2} = \qty{1.248}{s}$, trong khi trung bình của $T_1$ và $T_2$ là \qty{1.500}{s}, dài hơn \qty{20}{\%}. Phép kiểm tra tấm mỏng cho $T_1^2 + T_2^2 = \qty{5.04}{s^2}$, so với $T_3^2 = \qty{5.01}{s^2}$. Chúng lệch nhau \qty{0.45}{\%}, vì một cái hộp dày \qty{7.8}{mm} có $I_1 + I_2 = I_3 + mc^2/6$.

Điện thoại của bạn sẽ cho các chu kì khác, lệch vài phần trăm so với các số trên, vì khối lượng của nó không phân bố đều. Điều phải khớp là $T_{\hat{n}}$ bạn đo được và giá trị dự đoán từ chính $T_1$, $T_2$ và $\theta$ của bạn. Đọc từ các đỉnh trên bản ghi của con quay hồi chuyển, mỗi chu kì chính xác đến khoảng \qty{0.3}{\%}. Tỉ số biên độ đọc chính xác đến \qty{2}{\%} cho $\theta$ chính xác đến $0{,}45^\circ$, và $T_{\hat{n}}$ dự đoán chính xác đến khoảng \qty{0.6}{\%}. Đồng hồ bấm giây qua 10 dao động chính xác đến khoảng \qty{0.2}{s}, tức \qty{1.6}{\%} của $T_{\hat{n}}$, vẫn nhỏ hơn rất nhiều so với \qty{20}{\%} giữa quy tắc và giá trị trung bình.

::: figure fig:tns-lab-expect {fig=f4-12-lab-expect width=1}
Kết quả bài thí nghiệm nên cho với một hộp đồng chất giống chiếc điện thoại ở đầu chương. (a) Bản ghi của con quay hồi chuyển khi điện thoại treo ở một góc: vận tốc góc quanh $y$ và vận tốc góc quanh $x$, bằng $0{,}485$ lần, cả hai cùng chu kì \qty{1.248}{s}. (b) Chu kì theo góc $\theta$ giữa đường thẳng đứng và cạnh dài, từ @eq:tns-lab-periods (màu nhấn), với cạnh dài, đường chéo và cạnh ngắn (các chấm). Trung bình của hai cạnh, \qty{1.500}{s}, được đánh dấu ở đường chéo (vòng tròn rỗng).
:::

## Bài thí nghiệm cho thấy gì

Bước 4 và bước 5 cho ba chu kì, và bước 8 đổi chúng thành mômen quán tính, đến đây vẫn chỉ là phép đo. Bước 7 mới là phép kiểm tra. Chu kì quanh đường chéo không nằm giữa hai chu kì kia theo tỉ lệ của góc, mà gần chu kì ngắn hơn nhiều, vì trọng số trong @eq:tns-moment-axis là bình phương các côsin. Nếu sau khi đã đo góc mà vẫn lệch quá khoảng \qty{1}{\%}, thì có lẽ các trục chính của điện thoại hơi xoay khỏi các cạnh của nó, nên $I_{12}$ khác không trong hệ trục theo các cạnh. Hãy treo điện thoại ở góc trên còn lại: góc đổi dấu, và hiệu của hai chu kì đo được $I_{12}$ (@exr:tns-other-corner). Phép kiểm tra ở bước 8 xem điện thoại có phải là một tấm mỏng không, và nó luôn đạt dù khối lượng phân bố thế nào, vì $I_3 = I_1 + I_2$ đúng với mọi vật phẳng mỏng.

::: check chk:tns-phone-lab
1. Nếu hai sợi chỉ cách nhau \qty{12.0}{cm} thay vì \qty{6.0}{cm}, chu kì quanh cạnh dài sẽ là bao nhiêu?
2. Vì sao bài thí nghiệm không cần khối lượng của điện thoại để kiểm tra quy tắc cho đường chéo?
3. Điện thoại treo ở một góc, và con quay hồi chuyển cho vận tốc góc quanh $x$ bằng $0{,}50$ lần vận tốc góc quanh $y$. Tìm $\theta$.
:::
