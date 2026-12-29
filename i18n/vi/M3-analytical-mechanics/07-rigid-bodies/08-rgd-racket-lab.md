---
title: "Thực hành: chiếc điện thoại bị tung"
source: content/M3-analytical-mechanics/07-rigid-bodies/08-rgd-racket-lab.md
source_hash: "1df50ea6"
translator: agent:m1ch12
reviewed_by: ""
---

Phần mở đầu đã mời bạn tung một chiếc điện thoại trên giường. Con quay hồi chuyển trong máy có thể ghi lại cả chuyến bay. Ứng dụng miễn phí phyphox [@staacks2018] đọc cảm biến này trong thí nghiệm "Gyroscope (Rotation Rate)", hiển thị ba thành phần của vận tốc góc theo \unit{rad/s} [@phyphox-gyroscope]. Bài thực hành này ghi các lần tung quanh từng trục. Sau đó nó kiểm tra @eq:rgd-growth và thời điểm lật bằng các phương trình Euler, xuất phát từ sự quay đo được.

## Các trục của cảm biến

phyphox cho các thành phần trong hệ trục của điện thoại [@phyphox-sensors]. Trục $x$ hướng sang phải theo chiều ngang màn hình, $y$ hướng lên dọc cạnh dài, và $z$ hướng ra khỏi màn hình. Với một chiếc điện thoại có hình dạng như của ta, $y$ là trục 1, $x$ là trục 2 và $z$ là trục 3. Thứ tự $(y, x, z)$ là thứ tự thuận tay trái, nên các phương trình Euler cần đổi một dấu. Dùng $\omega_1 = \omega_y$, $\omega_2 = \omega_x$ và $\omega_3 = -\omega_z$.

Cảm biến không cần nằm ở khối tâm. @sec:rgd-angular-velocity đã chỉ ra rằng $\boldsymbol\omega$ như nhau với mọi điểm của một vật rắn, nên con quay hồi chuyển đọc được nó ở bất cứ chỗ nào trong máy. Các mômen lấy từ khối hộp của @eq:tns-box, với khối lượng và các cạnh của điện thoại bạn.

## Một chiếc điện thoại ghi được gì

Ba giới hạn quyết định bạn thấy được gì. Giới hạn thứ nhất là chuyến bay. Một chiếc điện thoại bay lên \qty{0.5}{m} trên tay bạn sẽ bay trong $2\sqrt{2h/g} = \qty{0.64}{s}$, và bay lên \qty{0.8}{m} cũng chỉ cho \qty{0.81}{s}. Giới hạn thứ hai là lần lật. Ở \qty{10}{rad/s}, lần tung mở đầu lật lần đầu sau \qty{0.94}{s}, rồi cứ \qty{1.61}{s} lại lật một lần. Thời gian ấy dài hơn mọi chuyến bay trên giường, nên một cú tung chậm không cho thấy lần lật nào.

Cách khắc phục là quay nhanh hơn. Theo @eq:rgd-flip-time, thời gian đến lần lật tỉ lệ với $1/\Omega$. Ở \qty{25}{rad/s}, tức bốn vòng mỗi giây, $\lambda = \qty{19.4}{s^-1}$. Với dao động lắc năm phần trăm quanh mỗi trục kia, lần lật đầu tiên đến \qty{0.29}{s} sau khi buông tay. Lần tiếp theo sẽ đến sau đó \qty{0.48}{s}.

Giới hạn thứ ba là cảm biến. Nhiều con quay hồi chuyển trong điện thoại chỉ đọc được đến $2000^\circ$ mỗi giây, tức \qty{34.9}{rad/s}, và cắt mọi giá trị lớn hơn thành một đỉnh phẳng. Trong một lần lật, sự quay chuyển từ trục 2 sang mặt phẳng của trục 1 và trục 3, với $0{,}99\,\Omega$ quanh trục 1 và $0{,}79\,\Omega$ quanh trục 3. Vậy $\lvert\omega_y\rvert$ tiến gần đến $\Omega$. Vì thế hãy giữ $\Omega$ dưới khoảng \qty{30}{rad/s}. Vùng làm việc của bài thực hành là quay từ 20 đến \qty{30}{rad/s}, bay lên khoảng nửa mét (@fig:rgd-window). Như thế mỗi chuyến bay có một lần lật, đôi khi hai.

::: figure fig:rgd-window {fig=m3-07-window width=0.8}
Một chiếc điện thoại bị tung cho thấy được gì. Các đường cong cho thời gian từ lúc buông tay đến lần lật đầu tiên theo tốc độ quay $\Omega$ quanh trục 2, với dao động lắc 2, 5 và 10 phần trăm quanh trục 1 và trục 3. Các đường nằm ngang là thời gian bay của một chiếc điện thoại bay lên 0,3; 0,5 và \qty{0.8}{m}. Trên \qty{34.9}{rad/s}, một con quay hồi chuyển có thang đo $2000^\circ$ mỗi giây sẽ cắt bản ghi.
:::

## Hai phép thử

Phép thử thứ nhất là thời điểm lật. Đọc $\boldsymbol\omega$ ở mẫu đầu tiên sau khi buông tay. Tính dần @eq:rgd-euler theo thời gian từ giá trị ấy với $\boldsymbol\tau = \mathbf{0}$, như với @fig:rgd-opening. Thời điểm $\omega_2$ tính được giảm qua không phải khớp với điểm không của $\omega_x$ trong bản ghi.

Phép thử thứ hai là tốc độ tăng. Dao động lắc có một phần tăng và một phần giảm, như @ex:rgd-opening-growth đã tìm ra. Trong hệ trục của điện thoại, chúng là hai tổng

$$ g_\pm = \omega_z \pm c\,\omega_y , \qquad c = \sqrt{\frac{I_1(I_2 - I_1)}{I_3(I_3 - I_2)}} , $$ {#eq:rgd-lab-parts}

với $c = 0{,}80$ cho chiếc điện thoại của chương này. Đầu chuyến bay, một tổng tăng như $\mathrm{e}^{\lambda t}$ và tổng kia giảm như $\mathrm{e}^{-\lambda t}$. Tổng nào tăng thì tùy theo chiều quay. Vậy đồ thị của $\ln\lvert g_\pm\rvert$ theo $t$ cho hai đường thẳng với hệ số góc $\pm\lambda$. Với các lần tung tính bằng máy ở 20 đến \qty{30}{rad/s}, một đường thẳng khớp đến khi $\lvert\omega_y\rvert$ đạt $\Omega/3$ cho $\lambda$ sai khác khoảng một phần trăm.

Tích $g_+g_-$ tự nó là một phép kiểm tra. Nó bằng $\omega_z^2 - c^2\omega_y^2$, một bội số của vế trái của @eq:rgd-separatrix. Vậy nó giữ nguyên trong suốt chuyến bay, kể cả qua các lần lật.

::: lab lab:rgd-tossed-phone (Chiếc điện thoại bị tung) {kind=home kit=extras}
*Mục tiêu.* Ghi lại chuyến bay tự do của một chiếc điện thoại được tung quanh từng trục trong ba trục của nó. Chỉ ra rằng chỉ lần tung quanh cạnh ngắn mới lật. Đo tốc độ tăng $\lambda$, và so thời điểm lật đầu tiên với các phương trình Euler xuất phát từ sự quay đo được.

*Dụng cụ.* Một chiếc điện thoại có con quay hồi chuyển và ứng dụng phyphox. Một cái giường hoặc ghế sofa có đệm dày. Một cái thước và một cái cân nhà bếp. Một máy tính có bảng tính, hoặc Python với numpy.

*Các bước.*

1. Cân điện thoại và đo ba cạnh của nó. Tìm $I_1$, $I_2$ và $I_3$ từ @eq:tns-box, rồi $c$ của @eq:rgd-lab-parts và $\lambda/\Omega$ của @eq:rgd-growth. Tung điện thoại có ốp hoặc không có ốp, và dùng cùng một khối lượng và các cạnh trong suốt bài.
2. Tìm thang đo của con quay hồi chuyển. Mở "Gyroscope (Rotation Rate)", rồi xoay mạnh điện thoại trong tay quanh $z$. Nếu bản ghi có một đỉnh phẳng, ghi lại giá trị của nó.
3. Quỳ cạnh giường, cầm điện thoại cao hơn mặt giường khoảng \qty{30}{cm}, màn hình hướng lên. Bắt đầu ghi. Hất điện thoại lên khoảng \qty{50}{cm} quanh $x$, lộn đầu đuôi, khoảng bốn vòng mỗi giây. Để nó rơi xuống giường, rồi dừng ghi và xuất dữ liệu.
4. Tìm chuyến bay trong bản ghi. Cú ném kết thúc ở chỗ các tốc độ quay thôi tăng, và lúc chạm giường là một cú giật mạnh. Ở giữa, tính $2K = \sum I_i\omega_i^2$ và $L^2 = \sum I_i^2\omega_i^2$ tại mỗi mẫu. Cả hai phải giữ phẳng trong phạm vi vài phần trăm. Đọc $\Omega = \omega_x$ lúc buông tay.
5. Tìm thời điểm của điểm không đầu tiên của $\omega_x$ sau khi buông tay. Tính dần @eq:rgd-euler từ mẫu đầu tiên của chuyến bay, với các dấu đã cho ở đầu mục này, rồi so các điểm không.
6. Vẽ $\ln\lvert g_+\rvert$ và $\ln\lvert g_-\rvert$ theo $t$, từ lúc buông tay đến khi $\lvert\omega_y\rvert$ đạt $\Omega/3$. Khớp một đường thẳng cho mỗi đồ thị, rồi so các hệ số góc với $\lambda$ của bước 1.
7. Thực hiện năm lần tung tốt với các tốc độ khác nhau từ 15 đến \qty{30}{rad/s}. Vẽ thời điểm lật đầu tiên theo $1/\Omega$.
8. Tung điện thoại quanh $y$ dọc cạnh dài, rồi tung phẳng quanh $z$, như tung bánh pizza. Tìm chu kì của các thành phần nhỏ vuông góc với trục quay, và so với @eq:rgd-wobble.

::: safety
Chỉ tung trên giường hoặc đệm dày, từ vị trí thấp, và không cao quá khoảng \qty{50}{cm}. Giữ khoảng trống không có người, vật nuôi, đèn và quạt trần. Một chiếc điện thoại rơi trượt khỏi giường có thể vỡ màn hình trên sàn cứng. Dùng ốp nếu bạn có, hoặc dùng một chiếc điện thoại cũ. Không tung điện thoại khi đang cắm dây sạc.
:::
:::

## Điều cần chờ đợi

::: figure fig:rgd-record {fig=m3-07-record width=1}
Một lần tung chiếc điện thoại ở \qty{25}{rad/s} với năm phần trăm dao động lắc, được tính như phyphox sẽ ghi, lấy mẫu mỗi \qty{10}{ms} trong một chuyến bay \qty{0.64}{s}. (a) Ba thành phần trong hệ trục của điện thoại. Sự quay $\omega_x$ giảm qua không tại \qty{0.29}{s}, trong khi $\omega_y$ vọt tới gần $-\Omega$ rồi trở lại. Các dải xám nằm ngoài $2000^\circ$ mỗi giây. (b) Hai tổng của @eq:rgd-lab-parts. Lôgarit của chúng nằm trên các đường thẳng hệ số góc $\pm\lambda$ cho đến lần lật, và tích của chúng giữ nguyên.
:::

Bản ghi của bạn nên giống @fig:rgd-record (a). Nếu cú tung đều, sau đoạn bằng phẳng của $\omega_x$ là một cú vọt nhanh qua không, cùng một đợt bùng lên của $\omega_y$ và $\omega_z$. Lúc chạm giường kết thúc bản ghi vài phần mười giây sau đó. Ở hình (b), hai đường thẳng tách nhau ngay từ đầu, với hệ số góc $\pm\qty{19.4}{s^-1}$ ở tốc độ này. Phép khớp ở bước 6 sẽ cho $\lambda$ sai khác vài phần trăm. Sai số lớn hơn thường đến từ các mômen.

Các mômen là điểm yếu. Một chiếc điện thoại thật không phải là một khối hộp đồng chất. Pin, camera và khung máy làm các trục chính lệch một chút khỏi các cạnh, và thay đổi các mômen của chúng. Độ phẳng của $2K$ ở bước 4 kiểm tra các mômen ấy. Với một lần tung tính bằng máy ở \qty{25}{rad/s}, sai số mười phần trăm ở $I_1$ làm $2K$ thay đổi 2,3 phần trăm trong chuyến bay. Với các mômen đúng, nó giữ phẳng. Nếu $2K$ của bạn dao động nhiều hơn hẳn mức nhiễu, hãy chỉnh $I_1$ và $I_3$ một chút cho đến khi nó phẳng. Các giá trị tốt nhất là một phép đo cho chính điện thoại của bạn.

Ở bước 7, các điểm nên nằm gần một đường thẳng qua gốc. Dao động lắc ban đầu khác nhau giữa các lần tung, nhưng @eq:rgd-flip-time chỉ phụ thuộc vào nó qua một hàm lôgarit. Ở bước 8, các thành phần nhỏ dao động, và không thành phần nào lớn dần. Ở \qty{25}{rad/s}, chu kì là \qty{0.32}{s} quanh $y$ và \qty{0.26}{s} quanh $z$, nên một chuyến bay cho thấy hai hoặc ba dao động.

::: check chk:rgd-lab
1. Vì sao bài thực hành này đòi hỏi quay từ \qty{20}{rad/s} trở lên, trong khi lần tung mở đầu chỉ có \qty{10}{rad/s}?
2. Bản ghi của bạn cho thấy $\omega_y$ phẳng ở \qty{34.9}{rad/s} trong \qty{40}{ms} khi lật. Chuyện gì đã xảy ra, và bạn thay đổi gì?
3. Trong một bản ghi, cả $2K$ lẫn $L^2$ dao động năm phần trăm trong chuyến bay. Nêu hai nguyên nhân có thể.
:::
