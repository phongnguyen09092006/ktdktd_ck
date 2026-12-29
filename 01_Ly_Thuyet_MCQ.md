# Ngân Hàng Câu Hỏi Lý Thuyết Trắc Nghiệm (MCQ) — Kỹ Thuật Điều Khiển Tự Động (ME2009)

> **Hướng dẫn luyện thi:** Bộ đề gồm **200 câu hỏi trắc nghiệm** (4 phương án A, B, C, D — duy nhất 1 đáp án đúng), được biên soạn và đối chiếu 100% theo toàn bộ tài liệu gốc của học phần, trộn phân tầng đều khắp các chuyên đề và chia thành **4 phần** (mỗi phần 50 câu, tương đương cấu trúc áp lực đề thi cuối kỳ 70 phút).
> - **Phần I (Câu 1 – Câu 50):** Gợi ý bấm giờ **35–40 phút**.
> - **Phần II (Câu 51 – Câu 100):** Gợi ý bấm giờ **35–40 phút**.
> - **Phần III (Câu 101 – Câu 150):** Gợi ý bấm giờ **35–40 phút**.
> - **Phần IV (Câu 151 – Câu 200):** Gợi ý bấm giờ **35–40 phút**.
> - Toàn bộ đáp án, giải thích chi tiết và trích dẫn nguồn nằm tách biệt ở nửa sau tài liệu.

## PHẦN I: CÂU HỎI LÝ THUYẾT (CÂU 1 – CÂU 50)

**Câu 1.** So sánh các cảm biến nhiệt độ thường gặp trong hệ cơ điện, phát biểu nào dưới đây tổng hợp ĐÚNG đặc tính của từng loại?

A. NTC giảm điện trở mạnh và phi tuyến theo nhiệt độ, Pt100 tăng tuyến tính khoảng $0.385\,\Omega/^\circ\text{C}$, cặp nhiệt điện có dải rộng nhất và bắt buộc bù mối nối lạnh
B. Cặp nhiệt điện cho tín hiệu điện áp lớn nhất nên không cần bù nhiệt độ mối nối lạnh mà vẫn đọc đúng nhiệt độ tuyệt đối
C. IC cảm biến nhiệt cho hệ số chuyển đổi $10\text{ mV}/^\circ\text{C}$ thấp hơn hẳn NTC nên luôn bị nhiễu áp đảo trong các hệ đo tín hiệu nhỏ, đồng thời điện áp ra phụ thuộc trực tiếp vào nguồn cấp nên không dùng được trong môi trường nhiệt độ dao động mạnh
D. Cả NTC, RTD và cặp nhiệt điện đều có đặc tính tăng tuyến tính như nhau nên chỉ khác nhau về dải đo và giá trị thành tiền

**Câu 2.** Phát biểu nào phân biệt chính xác độ phân giải lệnh PWM, bộ chuyển đổi DAC $N$-bit và ảnh hưởng động học của mạch giữ mẫu bậc không (ZOH)?

A. Độ phân giải lệnh PWM luôn cố định bằng $V_{\text{ref}}/2^N$ không phụ thuộc số mức đếm, và ZOH làm tăng biên độ tín hiệu gấp đôi tại tần số Nyquist
B. Độ phân giải DAC dùng $N_{\text{levels}} - 1$ vì luôn bỏ mức điện áp tối đa, còn ZOH chỉ tồn tại khi sử dụng mạch lọc thông thấp RC ở ngõ ra
C. Cả lệnh PWM lẫn DAC $N$-bit đều có bước phân giải $\text{LSB} = V_{\text{ref}}/(2^N - 1)$, còn ZOH giúp bù sớm góc pha tương ứng thời gian $T/2$
D. Độ phân giải lệnh PWM chia dải theo $N_{\text{levels}} - 1$, DAC thực thụ chia theo $2^N$, và ZOH tạo xấp xỉ độ trễ pha tương đương $T/2$ ($e^{-sT/2}$)

**Câu 3.** Thời gian xác lập $t_s$ được định nghĩa chặt chẽ như thế nào?

A. Là thời điểm đáp ứng đạt giá trị lớn nhất lần đầu tiên
B. Là lần đầu tiên đáp ứng cắt qua giá trị xác lập $y_{ss}$
C. Là thời điểm mà độ lệch giữa đáp ứng và giá trị xác lập nhỏ nhất lần đầu tiên
D. Là thời điểm đáp ứng đi vào và duy trì vĩnh viễn trong dải dung sai quanh $y_{ss}$

**Câu 4.** So sánh biến trở, LVDT và máy phát tốc DC làm cảm biến vị trí – tốc độ, phát biểu nào dưới đây là ĐÚNG?

A. Cả ba cảm biến trên đều có chung cơ cấu chổi than tiếp xúc với cổ góp nên cùng nhau sinh nhiễu tiếp xúc
B. LVDT dùng cuộn sơ cấp kích AC, lõi sắt từ di chuyển làm đổi điện áp thứ cấp nên không tiếp xúc, không mài mòn
C. Máy phát tốc DC cho $V=K_t\omega$ với dấu không đổi theo chiều quay, đồng thời hoàn toàn không có gợn áp đầu ra
D. Biến trở là cảm biến không tiếp xúc nên không mòn cơ khí và cho độ phân giải vị trí gần như liên tục hoàn hảo

**Câu 5.** Cấu trúc bộ điều khiển nào được dùng rộng rãi nhất trong đa số vòng điều khiển công nghiệp hiện nay?

A. Tỷ lệ – đạo hàm (PD): phù hợp đối tượng đáp ứng nhanh và ít nhiễu, vọt lố nhỏ
B. Tỷ lệ thuần (P): phù hợp mọi ứng dụng cần sai số xác lập bằng không
C. Đạo hàm độc lập (D): thường được dùng một mình để xóa sạch sai số xác lập
D. Tỷ lệ – tích phân (PI): triệt tiêu sai số xác lập, tốc độ trung bình

**Câu 6.** Khi kích thích một hệ thống tuyến tính bất biến ổn định bằng tín hiệu hình sin $x(t) = X\sin(\omega t)$, đáp ứng xác lập $y_{ss}(t)$ của hệ thống có đặc điểm gì?

A. Đầu ra vẫn là dao động hình sin cùng tần số $\omega$, có biên độ bằng $X|G(j\omega)|$ và pha lệch thêm một góc $\angle G(j\omega)$ so với đầu vào.
B. Đầu ra là dao động hình sin có tần số bị thay đổi thành $|G(j\omega)|\omega$, còn biên độ giữ nguyên bằng $X$ và pha không hề bị dịch chuyển.
C. Đầu ra là tổng hợp của các sóng hài bậc cao do hàm truyền luôn khuếch đại phi tuyến biên độ đầu vào theo hàm mũ của tần số $\omega$.
D. Đầu ra hội tụ về một hằng số xác lập bằng $X|G(0)|$ độc lập hoàn toàn với tần số kích thích $\omega$ của tín hiệu hình sin đầu vào.

**Câu 7.** Với mọi hệ vật lý có đa thức đặc trưng mang hệ số thực, các cực phức của phương trình đặc trưng luôn xuất hiện theo dạng nào?

A. Luôn nằm trên trục thực của mặt phẳng phức và đối xứng qua gốc tọa độ
B. Đứng đơn lẻ, có thể nằm bất kỳ vị trí nào trên mặt phẳng phức $s$
C. Theo từng cặp liên hợp phức $\sigma\pm j\omega$ đối xứng nhau qua trục thực
D. Theo cặp có cùng phần thực nhưng phần ảo luôn khác nhau về độ lớn

**Câu 8.** Khi lựa chọn cơ cấu chấp hành nhiệt giữa điện trở gia nhiệt (heater) và mô-đun nhiệt điện Peltier, đặc điểm bản chất nào cần lưu ý?

A. Hệ số làm lạnh COP của Peltier luôn loại bỏ hoàn toàn công suất điện tiêu thụ $P_{\text{el}}$ nên không cần gắn phiến tản nhiệt
B. Điện trở gia nhiệt có thể làm lạnh chủ động dưới nhiệt độ môi trường bằng cách đảo chiều dòng điện cấp vào hai đầu dây
C. Peltier vừa có thể làm lạnh vừa làm nóng nhờ đảo chiều dòng, nhưng mặt nóng luôn phải tản lượng nhiệt tổng $Q_h = Q_c + P_{\text{el}}$
D. Điện trở gia nhiệt chỉ tiêu thụ công suất phản kháng nên thời gian nâng nhiệt $t = Q/P$ không phụ thuộc vào nhiệt dung $mc\Delta T$

**Câu 9.** Trong encoder tuyệt đối (absolute encoder), lý do kỹ thuật chính khiến mã Gray được dùng thay cho mã nhị phân tự nhiên là gì?

A. Giúp tăng gấp bốn lần độ phân giải góc quay mà không cần thay đổi số vòng mã trên đĩa encoder
B. Đảm bảo hai vị trí kề nhau chỉ khác đúng một bit nên loại bỏ lỗi đọc sai tạm thời khi chuyển biên
C. Cho phép bỏ qua hoàn toàn việc ghi nhớ vị trí khi mất nguồn nhờ cơ chế tự đếm xung vuông pha
D. Giảm tần số xung đầu ra xuống một nửa để phù hợp trực tiếp với bộ chuyển đổi Sigma-Delta chậm

**Câu 10.** So sánh lựa chọn giữa động cơ bước (stepper) và động cơ servo công nghiệp, phát biểu nào dưới đây là ĐÚNG?

A. Stepper chạy vòng hở, rẻ, nhưng mô-men giảm nhanh ở tốc độ cao và dễ mất bước khi quá tải; servo vòng kín giữ mô-men tốt ở tốc độ cao, không mất bước
B. Động cơ servo lúc nào cũng có giá thành thấp và cấu tạo đơn giản hơn stepper nên luôn được ưu tiên chọn cho các ứng dụng không đòi hỏi định vị chính xác
C. Động cơ bước luôn chạy theo cấu hình vòng kín có tích hợp cảm biến vị trí nên không bao giờ mất bước cơ khí khi gặp tải va chạm vượt mức
D. Hai loại động cơ này vận hành y hệt nhau về nguyên lý vì chúng chỉ khác nhau ở cách đấu dây cuộn dây bên trong stato của động cơ

**Câu 11.** Điều kiện bắt buộc để áp dụng chính xác Định lý giá trị cuối (FVT) $\lim_{t\to\infty} f(t) = \lim_{s\to 0} sF(s)$ là gì?

A. Mọi điểm không (zero) của $F(s)$ đều phải có giá trị thực âm, không cần quan tâm vị trí cực
B. Mọi điểm cực của $F(s)$ đều nằm trên trục ảo $j\omega$ để tín hiệu dao động đều không tắt dần
C. Mọi điểm cực của $sF(s)$ đều phải nằm hoàn toàn trong nửa trái mở mặt phẳng phức (open LHP)
D. Mọi điểm cực của $sF(s)$ đều phải nằm hoàn toàn bên phải trục ảo $j\omega$ mặt phẳng phức

**Câu 12.** Nguyên nhân trực tiếp nào gây ra vọt lố lớn kéo dài khi bộ điều khiển PID có khâu tích phân vừa thoát khỏi trạng thái bão hòa của cơ cấu chấp hành?

A. Khâu đạo hàm tạo cú giật lớn tại thời điểm thay đổi tín hiệu đặt của hệ thống điều khiển
B. Khi cơ cấu chấp hành bão hòa, cảm biến đo ngõ ra ngừng hoạt động và bộ điều khiển mất tín hiệu hồi tiếp
C. Sai số lượng tử hóa của bộ chuyển đổi analog-digital tích lũy dần theo thời gian
D. Tích phân vẫn cộng dồn sai số suốt thời gian bão hòa, sau đó phải "trả" phần đã tích lũy

**Câu 13.** Xét hệ bậc nhất $\tau\dot{y}(t) + y(t) = Ku(t)$ chịu tác động đầu vào nấc đơn vị $u(t) = 1$, ý nghĩa đúng của hằng số thời gian $\tau$ là gì?

A. Tại $t = \tau$, đáp ứng $y(t)$ đạt đỉnh vọt lố lớn nhất; giá trị $\tau$ càng lớn thì hệ đáp ứng càng nhanh
B. Tại $t = \tau$, đáp ứng $y(t)$ đạt xấp xỉ $63.2\%$ giá trị $K$; hệ coi như xác lập sau khoảng $4\tau$ đến $5\tau$
C. Tại $t = \tau$, đáp ứng $y(t)$ đạt xấp xỉ $36.8\%$ giá trị $K$; hệ coi như xác lập sau khoảng $1\tau$ đến $2\tau$
D. Tại $t = \tau$, đáp ứng $y(t)$ đạt chính xác $100\%$ giá trị $K$; hệ bắt đầu dao động tắt dần từ $2\tau$

**Câu 14.** Sau khi hoàn tất lập bảng Routh cho một đa thức đặc trưng (không rơi vào trường hợp đặc biệt), số lần đổi dấu ở cột thứ nhất của bảng cho biết thông tin gì?

A. Số cặp nghiệm phức liên hợp có độ tắt dần nhỏ hơn một nằm ở nửa trái mặt phẳng phức.
B. Số lượng cực của hệ thống nằm ở nửa phải mặt phẳng phức (RHP) gây mất ổn định.
C. Số lượng cực đơn nằm ngay trên trục ảo $j\omega$ tạo ra dao động biên độ không đổi.
D. Tổng số nghiệm thực âm của phương trình đặc trưng nằm trên trục thực bên trái trục ảo.

**Câu 15.** Bên trong một bộ điều khiển (PLC, MCU hoặc Industrial PC), ba bước xử lý cốt lõi diễn ra theo đúng thứ tự nào?

A. So sánh → Tính toán → Quyết định (COMPARE → COMPUTE → DECIDE)
B. So sánh → Quyết định → Tính toán (COMPARE → DECIDE → COMPUTE)
C. Tính toán → So sánh → Quyết định (COMPUTE → COMPARE → DECIDE)
D. Quyết định → Tính toán → So sánh (DECIDE → COMPUTE → COMPARE)

**Câu 16.** Khi phân tích tiệm cận Bode của cặp cực phức liên hợp bậc hai $1/[1 + 2\zeta(j\omega/\omega_n) + (j\omega/\omega_n)^2]$, đặc điểm biến thiên biên độ và pha quanh tần số tự nhiên $\omega_n$ là gì?

A. Biên độ gãy sang độ dốc $+40$ dB/dec phía trên $\omega_n$, còn pha đi từ $0^\circ$ qua $+90^\circ$ tại $\omega_n$ rồi tiệm cận tới $+180^\circ$ ở tần số cao.
B. Biên độ gãy sang độ dốc $-20$ dB/dec phía trên $\omega_n$, còn pha đi từ $0^\circ$ qua $-45^\circ$ tại $\omega_n$ rồi tiệm cận tới $-90^\circ$ ở tần số cao.
C. Biên độ giữ nguyên phẳng $0$ dB phía trên $\omega_n$ bất kể bậc mẫu số, còn pha thay đổi tuần hoàn giữa $-90^\circ$ và $+90^\circ$.
D. Biên độ gãy sang độ dốc $-40$ dB/dec phía trên $\omega_n$, còn pha đi từ $0^\circ$ qua $-90^\circ$ tại $\omega_n$ rồi tiệm cận tới $-180^\circ$ ở tần số cao.

**Câu 17.** Khi chuyển một phương trình vi phân tuyến tính hệ số hằng (với mọi điều kiện đầu bằng không) sang hàm truyền $G(s)=Y(s)/U(s)$, quy tắc sắp xếp đa thức tử số và mẫu số nào là đúng?

A. Cả tử số và mẫu số đều lấy hệ số phía đầu ra $y(t)$, chỉ khác dấu cộng trừ ở các số hạng bậc lẻ
B. Bậc của $s$ ở tử số và mẫu số bằng đúng tổng các giá trị điều kiện đầu của $u(t)$ và $y(t)$
C. Đa thức tử số lấy hệ số phía đạo hàm đầu ra $y(t)$, còn mẫu số lấy hệ số phía đạo hàm đầu vào $u(t)$
D. Đa thức tử số lấy hệ số phía đạo hàm đầu vào $u(t)$, còn mẫu số lấy hệ số phía đạo hàm đầu ra $y(t)$

**Câu 18.** Đặc điểm cốt lõi nào nhận diện chính xác một hệ thống điều khiển vòng hở (Open-loop control)?

A. Tín hiệu điều khiển được tạo độc lập với ngõ ra và không dùng thông tin ngõ ra để chỉnh sai số
B. Tín hiệu điều khiển luôn biến thiên theo độ chênh lệch giữa giá trị đặt và giá trị đo được
C. Hệ thống tự động bù trừ chính xác mọi nhiễu tải bên ngoài mà không cần bất kỳ cảm biến nào
D. Tín hiệu ngõ ra liên tục được đưa quay lại so sánh trực tiếp với tín hiệu đặt ở đầu vào

**Câu 19.** Cách phân biệt nào sau đây diễn đạt chính xác ba khái niệm Trạng thái (State), Sự kiện (Event) và Điều kiện chuyển (Transition condition) trong thiết kế tuần tự?

A. Trạng thái được duy trì, sự kiện xảy ra tức thời, điều kiện chuyển kết hợp logic các sự kiện
B. Điều kiện chuyển là tên khác của cơ cấu chấp hành, còn trạng thái là biểu thức logic AND/OR
C. Sự kiện luôn duy trì bền vững sau khi xảy ra, còn trạng thái chỉ là xung kích hoạt tức thời
D. Trạng thái là biến tức thời không lưu giữ, còn sự kiện luôn tồn tại liên tục suốt chu trình máy

**Câu 20.** Khi làm việc trên MATLAB, tổ hợp thao tác nào mô tả đúng tác dụng của hai lệnh `clc` và `whos`?

A. `clc` khởi tạo mảng gồm toàn giá trị một; `whos` trả về số lượng dòng và cột của một ma trận số
B. `clc` đóng toàn bộ cửa sổ đồ thị đang mở; `whos` hiển thị hướng dẫn sử dụng của một hàm MATLAB
C. `clc` xóa nội dung hiển thị trên Command Window; `whos` liệt kê biến kèm kích thước và kiểu dữ liệu
D. `clc` xóa toàn bộ các biến khỏi bộ nhớ; `whos` vẽ đồ thị đáp ứng thời gian của biến đã chọn

**Câu 21.** Khi thiết kế bộ điều khiển PD cho một đối tượng bậc hai bằng phương pháp gán cực, đôi khi cặp cực vòng kín đã nằm đúng vùng yêu cầu $POT$ nhỏ nhưng đáp ứng bậc thang thực tế lại vọt lố lớn hơn nhiều so với công thức lý thuyết bậc hai chuẩn. Nguyên nhân chính là gì?

A. Do công thức tính $POT$ của hệ bậc hai chuẩn chỉ đúng khi tất cả các cực vòng kín đều là cực thực âm phân biệt không có dao động.
B. Do phép gán cực chỉ kiểm soát được sai số xác lập ở vô cùng mà hoàn toàn không thể thay đổi giá trị hệ số tắt dần $\zeta$ của cặp cực.
C. Do điểm không $z = -K_p/K_d$ của bộ điều khiển PD nằm trong hàm truyền vòng kín làm biến dạng đáp ứng quá độ khác với mô hình chuẩn.
D. Do khâu đạo hàm sinh thêm một cực nằm ngay trên trục ảo làm xuất hiện dao động cộng hưởng kéo dài bên cạnh đáp ứng tự do.

**Câu 22.** Với tủ lạnh giữ nhiệt trong dải $3\text{–}5^\circ\text{C}$, luật hysteresis tác động của máy nén ra sao so với lò gia nhiệt?

A. Máy nén bật ON khi $y>y_H$ và cũng tắt OFF ngay khi vượt qua ngưỡng trên cùng một hành vi đó
B. Máy nén bật ON khi $y<y_L$, tắt OFF khi $y>y_H$, hoàn toàn trùng chiều với luật của lò gia nhiệt
C. Máy nén luôn chạy liên tục không ngừng còn việc giữ nhiệt đạt được bằng cách điều chu kỳ nguồn điện, nên dải nhiệt dao động luôn đối xứng quanh giá trị đặt
D. Bật ON khi $y>y_H$, tắt OFF khi $y<y_L$, giữ nguyên trạng thái trong dải trễ; ngược chiều so với lò gia nhiệt

**Câu 23.** Trong thiết kế gán cực, khi đặt cực không trội quá gần cặp cực trội (chỉ xa hơn khoảng $2$ lần) so với khi đặt xa $5$ lần, hiện tượng nào dưới đây xảy ra?

A. Hệ luôn mất ổn định vì cực không trội quá gần sẽ bị kéo về nửa phải mặt phẳng $s$
B. Đáp ứng thực khớp chính xác với mô hình bậc 2 vì mọi cực đều đóng góp như nhau vào quá độ
C. Không khác biệt vì khoảng cách cực không trội không ảnh hưởng đến đáp ứng quá độ
D. Đáp ứng thực tế biến dạng rõ so với dự đoán bậc 2: chậm hơn hoặc $POT$ vượt chỉ tiêu do ảnh hưởng của zero

**Câu 24.** Trên đồ thị đáp ứng tần số biên độ của một hệ thống điều khiển, tần số băng thông $\omega_{BW}$ (bandwidth) được định nghĩa theo ngưỡng suy giảm nào so với độ lợi tại tần số bằng $0$?

A. Tần số tại đó biên độ đáp ứng giảm xuống còn $0.500$ lần $|G(0)|$, tương ứng mức suy giảm $-6$ dB.
B. Tần số tại đó biên độ đáp ứng giảm xuống còn $0.707$ lần $|G(0)|$, tương ứng mức suy giảm $-3$ dB.
C. Tần số tại đó góc pha của đáp ứng chuyển đúng qua giá trị $-180^\circ$ không xét đến biên độ.
D. Tần số tại đó biên độ đáp ứng giảm xuống còn $0.100$ lần $|G(0)|$, tương ứng mức suy giảm $-20$ dB.

**Câu 25.** Trong quá trình chỉnh định thủ công, tín hiệu điều khiển bị nhiễu giật làm cơ cấu chấp hành rung. Theo quy tắc thực hành, nên xử lý thế nào?

A. Giảm hệ số đạo hàm $K_d$ hoặc thêm lọc cho khâu đạo hàm
B. Tăng hệ số tích phân $K_i$ đến khi sai số xác lập biến mất hoàn toàn và không trở lại
C. Tăng hệ số tỷ lệ $K_p$ cho tín hiệu lệnh mạnh hơn
D. Dừng chỉnh định và thay bộ điều khiển hiện tại bằng một cấu trúc điều khiển khác

**Câu 26.** Phát biểu nào dưới đây về các lệnh MATLAB cho Laplace và hệ kín là ĐÚNG?

A. Lệnh `laplace(f)` tự nhận biết biến thời gian và biến $s$ mà không cần khai báo biến ký hiệu nào cả trong phiên làm việc
B. Phải khai báo `syms t s` trước khi gọi `laplace`/`ilaplace`; `feedback(Kp*G,1)` là vòng hồi tiếp âm đơn vị
C. `feedback(Kp*G,1)` tạo vòng hồi tiếp dương quanh hệ thống
D. `tf(num,den)` đòi hỏi hai vector hàng bằng nhau phần tử từng cặp

**Câu 27.** Trong hệ trạm bơm tăng áp giữ áp suất đầu ra không đổi, cách ghép phần tử nào dưới đây là SAI?

A. Cảm biến đo áp suất đầu đường ống — phần tử cảm biến (sensor)
B. Biến điều khiển của hệ là độ dày của đường ống dẫn nước
C. Thay đổi lưu lượng tiêu thụ của người dùng — nhiễu (disturbance)
D. Bộ bơm kết hợp biến tần VFD — cơ cấu chấp hành (actuator)

**Câu 28.** Trong các ứng dụng điều khiển tự động điển hình, cặp đại lượng điều khiển và hệ thống nào dưới đây được ghép KHÔNG đúng?

A. Rung động — hệ thống treo chủ động giảm xóc trên xe
B. Vị trí — bàn gia công theo trục của máy CNC
C. Nhiệt độ — mức chất lỏng trong bồn chứa nước
D. Vận tốc — hệ thống kiểm soát hành trình trên ô tô

**Câu 29.** Trong tiêu chuẩn ổn định Routh–Hurwitz, vai trò của điều kiện tất cả các hệ số $a_0, a_1, \dots, a_n$ của đa thức đặc trưng đều tồn tại (khác $0$) và cùng dấu là gì?

A. Đây là điều kiện cần để kết luận nhanh hệ không ổn định khi thiếu hệ số hoặc trái dấu, nhưng chưa đủ để khẳng định ổn định với bậc cao.
B. Đây là điều kiện đủ duy nhất cho đa thức mọi bậc để khẳng định mọi cực đều nằm hoàn toàn ở nửa trái mặt phẳng phức $s$.
C. Đây là điều kiện cho biết chính xác số lượng cực nằm ở nửa phải mặt phẳng phức mà không cần tính thêm bất kỳ định thức hàng nào.
D. Đây chỉ là điều kiện hình thức giúp đảm bảo hàng đầu tiên của bảng Routh không bị thiếu cột khi sắp xếp theo lũy thừa giảm dần.

**Câu 30.** Đối với động cơ RC servo tiêu chuẩn dùng trong mô hình và robot nhỏ, thông số nào của tín hiệu PWM chu kỳ $20\text{ ms}$ ($50\text{ Hz}$) quyết định trực tiếp góc quay trục?

A. Cực tính điện áp cấp ngược hoặc thuận vào hai dây nguồn giúp mạch phản hồi nội bộ tự dò vị trí
B. Tần số xung PWM thay đổi liên tục từ $50\text{ Hz}$ lên $20\text{ kHz}$ để giảm tiếng ồn cuộn dây khi quay
C. Biên độ đỉnh của xung kích được tăng giảm tuyến tính trong dải $0\text{–}10\text{ V}$ để ánh xạ góc $0^\circ$ đến $180^\circ$
D. Độ rộng xung mức cao $t_{\text{on}}$ trong dải $1.0\text{–}2.0\text{ ms}$ ($1.5\text{ ms}$ ứng với góc giữa $90^\circ$)

**Câu 31.** Trong lưu đồ (flowchart) thiết kế tuần tự, ký hiệu nào được dùng để kiểm tra điều kiện để phân nhánh hoặc tạo vòng lặp chờ?

A. Hình chữ nhật (Process) — thực thi hành động hoặc đặt ngõ ra
B. Mũi tên nối — thể hiện hướng dòng tín hiệu trong quy trình
C. Hình thoi (Decision) — trả về Yes/No để phân nhánh hoặc chờ
D. Hình oval (Terminator) — đánh dấu điểm bắt đầu và kết thúc

**Câu 32.** Trong hệ điều tốc động cơ DC một chiều giữ tốc độ 1000 vòng/phút có dùng encoder (bộ mã hóa vòng quay), cách xác định phần tử nào dưới đây là SAI?

A. Mạch cầu H (H-bridge) là mạch giao tiếp công suất của hệ thống
B. Vi điều khiển đảm nhiệm vai trò bộ điều khiển trung tâm của hệ thống
C. Nhiễu của hệ gồm trọng lượng vỏ động cơ và nhiễu EMI trên dây encoder
D. Encoder gắn quay đồng trục với động cơ để đo tốc độ quay thực tế của hệ

**Câu 33.** Đáp ứng thời gian tổng cộng $y(t)$ của một hệ thống điều khiển được phân tách thành hai dạng nào sau đây?

A. Đáp ứng tần số thấp $y_{lf}(t)$ do quán tính và đáp ứng tần số cao $y_{hf}(t)$ do sai số lượng tử
B. Đáp ứng vòng hở $y_{ol}(t)$ khi không có cảm biến và đáp ứng vòng kín $y_{cl}(t)$ khi gắn hồi tiếp
C. Đáp ứng quá độ $y_{tr}(t)$ diễn ra lúc chuyển tiếp và đáp ứng xác lập $y_{ss}(t)$ khi thời gian đủ lớn
D. Đáp ứng tuyến tính $y_l(t)$ khi tín hiệu vào nhỏ và đáp ứng phi tuyến $y_{nl}(t)$ khi tín hiệu vào lớn

**Câu 34.** Khi phân tích đặc tính tĩnh và hiệu chuẩn cảm biến, nhận định nào sau đây là chính xác?

A. Hiện tượng trễ (hysteresis) phản ánh độ chênh lệch lớn nhất giữa đặc tính lúc tăng và lúc giảm tại cùng giá trị đầu vào
B. Hiệu chuẩn 1 điểm khử được cả sai số lệch không (offset) lẫn sai số hệ số khuếch đại (gain) trên toàn dải đo
C. Sai số tuyến tính (linearity) chỉ xuất hiện khi nhiệt độ môi trường làm thay đổi điện trở dây dẫn theo quy luật hàm mũ
D. Hiệu chuẩn 2 điểm chỉ có tác dụng làm trơn nhiễu tần số cao mà không thể điều chỉnh hệ số góc của đường đặc tính tĩnh

**Câu 35.** Ở robot dò đường dùng hai cảm biến hồng ngoại (IR), mạch Schmitt trigger đảo và transistor PNP lái động cơ (quy ước $S=1$ khi gặp vạch đen làm tắt động cơ, $S=0$ nền trắng bật động cơ), trạng thái $(S_L, S_R) = (1, 0)$ sẽ điều khiển robot ra sao?

A. Tắt cả hai động cơ để dừng robot ngay lập tức vì phát hiện giao lộ vạch đen cắt ngang trước mũi xe
B. Bật đồng thời cả hai động cơ ($M_L=1, M_R=1$) để robot chạy thẳng vượt qua vạch đen theo quán tính
C. Bật động cơ trái và tắt động cơ phải ($M_L=1, M_R=0$) để robot rẽ phải quay lại vùng nền trắng
D. Tắt động cơ trái và bật động cơ phải ($M_L=0, M_R=1$) để robot rẽ trái bám theo vạch đen

**Câu 36.** Thứ tự nào dưới đây đúng cho quy trình 4 bước chuyển phương trình vi phân sang hàm truyền?

A. Đặt điều kiện đầu bằng 0 → lập tỉ số → biến đổi Laplace hai vế → gom số hạng chứa ngõ vào
B. Biến đổi Laplace hai vế → đặt điều kiện đầu bằng 0 → gom số hạng $Y(s),U(s)$ → lập tỉ số $G(s)=Y(s)/U(s)$
C. Biến đổi Laplace hai vế → lập tỉ số → gom số hạng → đặt điều kiện đầu bằng 0
D. Lập tỉ số đầu ra trên ngõ vào → biến đổi Laplace → đặt điều kiện đầu bằng 0 → gom các số hạng chứa $Y(s)$ và $U(s)$

**Câu 37.** Đặc tính "có nhớ" của dải trễ (hysteresis) $[y_L, y_H]$ với độ rộng $W = 2\delta$ hoạt động ra sao và dẫn đến sự đánh đổi thiết kế nào?

A. Dải trễ chỉ nhớ giá trị đặt $r$ trước khi mất điện; tăng $W$ làm rút ngắn chu kỳ đóng cắt $T$ và giảm sai số điều khiển
B. Bên trong $[y_L, y_H]$ ngõ ra dao động ngẫu nhiên giữa $0$ và $1$; giảm $W$ xuống gần $0$ luôn giúp thiết bị cơ khí bền nhất
C. Bên trong $[y_L, y_H]$ ngõ ra luôn bị cưỡng bức về $0$; tăng $W$ giúp vừa giảm biên độ dao động vừa kéo dài tuổi thọ relay
D. Trong $[y_L, y_H]$ ngõ ra giữ trạng thái cũ; tăng $W$ giảm tần suất đóng cắt (bền relay) nhưng tăng biên độ dao động

**Câu 38.** Trong sơ đồ bảo vệ an toàn nhiều lớp của hệ tuần tự, cách ghép nào dưới đây là ĐÚNG?

A. Khóa chéo phần mềm hoạt động độc lập, không cần đến khóa chéo phần cứng
B. Công tắc hành trình giới hạn giữ vai trò phát hiện lỗi logic phần mềm điều khiển
C. Giám sát quá thời gian phát hiện kẹt cơ khí hoặc hỏng cảm biến ở bước event-driven
D. Giám sát quá thời gian là lớp bảo vệ thừa, có thể thay thế hoàn toàn khóa chéo phần cứng

**Câu 39.** Đáp ứng toàn phần của một hệ điều khiển tuyến tính gồm đáp ứng cưỡng bức và đáp ứng tự nhiên. Phát biểu nào dưới đây về tính ổn định của hệ LTI là ĐÚNG?

A. Tính ổn định được quyết định bởi đáp ứng cưỡng bức vì hình dạng của nó do tín hiệu vào quyết định trực tiếp
B. Tính ổn định được quyết định bởi thành phần xác lập vì nó phản ánh giá trị cuối của ngõ ra khi quá độ đã tắt hẳn
C. Tính ổn định được quyết định bởi đáp ứng tự nhiên vì dạng của nó phụ thuộc nghiệm phương trình đặc trưng
D. Mọi thành phần của đáp ứng toàn phần đều quyết định ổn định như nhau nên không cần tách riêng

**Câu 40.** Phát biểu nào dưới đây về các loại sai số của hệ đo là ĐÚNG?

A. Độ phân giải cao không đồng nghĩa độ chính xác cao; sai số hệ thống gây lệch cố định và khắc phục bằng hiệu chuẩn, sai số ngẫu nhiên gây phân tán và giảm bằng lọc hoặc trung bình nhiều mẫu
B. Hiệu chuẩn có thể loại bỏ được cả sai số ngẫu nhiên lẫn sai số hệ thống vì cả hai đều là hằng số theo thời gian của hệ đo
C. Độ phân giải càng cao thì độ chính xác tự động càng cao vì bước lượng tử hóa đủ nhỏ để bắt mọi thay đổi của đại lượng đo, đồng thời sai số hệ thống và ngẫu nhiên được xử lý bằng cùng một biện pháp
D. Sai số ngẫu nhiên là nguồn lệch trung bình cố định của phép đo nên chỉ có thể khắc phục bằng cách hiệu chuẩn một điểm

**Câu 41.** Với hệ bậc hai chuẩn $\ddot{y} + 2\zeta\omega_n\dot{y} + \omega_n^2 y = K\omega_n^2 u$, chế độ tắt dần nào giúp hệ đạt trạng thái xác lập nhanh nhất mà không dao động hay vọt lố?

A. Chế độ tắt dần tới hạn ($\zeta = 1$), đáp ứng nhanh nhất có thể mà không xảy ra vọt lố
B. Chế độ thiếu tắt dần ($0 < \zeta < 1$), đáp ứng tăng nhanh kèm theo các đỉnh dao động tắt dần
C. Chế độ quá tắt dần ($\zeta > 1$), đáp ứng hội tụ chậm nhất do lực cản nhớt quá lớn
D. Chế độ không tắt dần ($\zeta = 0$), đáp ứng dao động điều hòa liên tục với biên độ không đổi

**Câu 42.** Vì sao bộ điều khiển tỷ lệ P thuần về cơ bản luôn để lại sai số xác lập khác không trên đa số đối tượng thực?

A. Vì khâu đạo hàm khuếch đại mạnh nhiễu tần số cao nên ngõ ra bị nhiễu giật và sai số luôn tồn tại dai dẳng trong suốt quá trình vận hành
B. Vì không được phép tăng hệ số tỷ lệ $K_p$ quá cao để giữ ổn định cho hệ thống
C. Vì khâu tích phân cộng dồn sai số khiến ngõ ra dao động liên tục
D. Vì khâu P không có ký ức; muốn duy trì ngõ ra khác $0$ thì tín hiệu điều khiển phải khác $0$ nên sai số không thể về $0$

**Câu 43.** Khi thiết kế bộ điều khiển PID bằng phương pháp gán cực cho đối tượng bậc hai (tạo hệ vòng kín bậc ba gồm một cặp cực trội mong muốn và một cực thứ ba), nguyên tắc đặt cực thứ ba như thế nào để đáp ứng thực tế bám sát dự đoán bậc hai?

A. Đặt cực thứ ba trùng sát với cặp cực trội hoặc gần trục ảo hơn để cả ba cực cùng đóng góp đồng đều vào quá trình dao động.
B. Đặt cực thứ ba ở nửa trái với $|\operatorname{Re}(s_3)|$ gấp $4\text{–}5$ lần $|\operatorname{Re}(\text{cực trội})|$ để mode này tắt nhanh.
C. Đặt cực thứ ba ngay tại gốc tọa độ để tăng thêm độ lợi tích phân và triệt tiêu triệt để độ vọt lố khi hệ thống nhận bậc thang.
D. Đặt cực thứ ba nằm ở nửa phải sát trục ảo để bù lại độ trễ pha do khâu tích phân gây ra trong quá trình đáp ứng quá độ.

**Câu 44.** Định lý Giá trị đầu (Initial Value Theorem) được phát biểu như thế nào?

A. $\lim_{t\to\infty}f(t)=\lim_{s\to\infty}F(s)$
B. $\lim_{t\to\infty}f(t)=\lim_{s\to 0}F(s)$
C. $\lim_{t\to 0^+}f(t)=\lim_{s\to\infty}sF(s)$
D. $\lim_{t\to 0^+}f(t)=\lim_{s\to 0}sF(s)$

**Câu 45.** Nhóm ghép đôi đại lượng vật lý với loại cảm biến (Sensor) phù hợp nào sau đây là chính xác hoàn toàn?

A. Vị trí/tốc độ: Encoder; Lực: Load cell; Nhiệt độ: Thermocouple; Chuyển động quay/vận tốc góc: Gyroscope
B. Vị trí/tốc độ: Flowmeter; Lực: Gyroscope; Nhiệt độ: Accelerometer; Chuyển động quay/vận tốc góc: Load cell
C. Vị trí/tốc độ: RTD; Lực: Rotary potentiometer; Nhiệt độ: FSR; Chuyển động quay/vận tốc góc: Thermocouple
D. Vị trí/tốc độ: Load cell; Lực: NTC; Nhiệt độ: Encoder; Chuyển động quay/vận tốc góc: Flowmeter

**Câu 46.** Phát biểu nào sau đây định nghĩa đầy đủ và chính xác nhất về hàm truyền (transfer function) $G(s) = Y(s)/U(s)$ của một hệ thống?

A. Tỷ số giữa biến đổi Laplace của đầu ra và đầu vào với giả thiết mọi điều kiện đầu bằng không
B. Tỷ số giữa giá trị tức thời của đầu ra $y(t)$ và đầu vào $u(t)$ trực tiếp trong miền thời gian
C. Tỷ số giữa biến đổi Laplace của đầu vào và đầu ra khi duy trì điều kiện đầu khác không tùy ý
D. Hiệu số giữa biến đổi Laplace của tín hiệu đặt và tín hiệu nhiễu đo tác động tại cảm biến

**Câu 47.** Phát biểu nào dưới đây phân biệt ĐÚNG nội dung của hàm truyền $G(s)$ và hàm đáp ứng tần số $G(j\omega)$?

A. $G(j\omega)$ đầy đủ hơn vì nó mô tả được cả đáp ứng quá độ còn $G(s)$ chỉ dùng cho hệ ổn định biên mà thôi
B. $G(s)$ chứa trọn vẹn hành vi động học, còn $G(j\omega)$ chỉ thấy dọc trục ảo nên mô tả đáp ứng xác lập hình sin
C. Hai hàm này mang thông tin hoàn toàn như nhau vì chúng chỉ khác nhau cách viết chứ không khác nội dung, nên dùng hàm nào cũng cho cùng một kết luận đánh giá hệ
D. Cả hai chỉ dùng được khi hệ ổn định tiệm cận nên không có sự phân biệt nào về phạm vi thông tin

**Câu 48.** Ưu điểm đặc trưng của hệ điều khiển vòng kín so với hệ điều khiển vòng hở là gì?

A. Tự động sửa sai số và kháng tốt nhiễu tác động vào ngõ ra
B. Chất lượng điều khiển phụ thuộc chủ yếu vào hiệu chuẩn ban đầu
C. Cấu trúc đơn giản, chi phí thấp và dễ triển khai hơn hẳn
D. Hoạt động độc lập, không cần phần tử đo ngõ ra hệ thống

**Câu 49.** So sánh hệ chấp hành khí nén ($6\text{–}10\text{ bar}$) và hệ chấp hành thủy lực ($100\text{–}300\text{ bar}$), đặc điểm đối chiếu nào chính xác?

A. Cả hai hệ thống đều bỏ qua định luật Pascal và chỉ tính lực đầu ra dựa trên tổn hao nhiệt $P = I^2R$ của van điện từ
B. Khí nén sạch, nhanh nhưng chịu tính nén nên lực vừa; thủy lực áp cao cho lực lớn và độ cứng vị trí cao
C. Thủy lực có áp suất làm việc thấp hơn khí nén rất nhiều nên chỉ thích hợp cho các cơ cấu kẹp nhẹ tốc độ cao
D. Khí nén tạo lực cực lớn và giữ vị trí cứng vững hơn thủy lực nhờ chất khí hoàn toàn không thể bị nén lại

**Câu 50.** Trong định hướng của học phần, nội dung được xây quanh 4 trụ cột: cấu trúc hệ, thành phần, nguyên lý hoạt động và kết nối tín hiệu. Phương án nào KHÔNG thuộc 4 trụ cột đó?

A. Cấu trúc tổng thể của hệ thống điều khiển (structure)
B. Tối ưu hóa chi phí sản xuất và giá thành
C. Nguyên lý hoạt động của từng thành phần
D. Thành phần phần cứng của hệ thống

---

## PHẦN II: CÂU HỎI LÝ THUYẾT (CÂU 51 – CÂU 100)

**Câu 51.** Phát biểu nào dưới đây về mạch điều hòa tín hiệu dùng op-amp (đệm trở kháng, hiệu ứng tải, GBW) là ĐÚNG?

A. Hiệu ứng tải xảy ra khi op-amp không có hồi tiếp âm còn mạch đệm chỉ cần thiết cho tín hiệu một chiều
B. Mạch đệm voltage follower có trở kháng vào nhỏ và trở kháng ra lớn nên phù hợp đặt ngay sau cầu phân áp để tăng sụt áp, đồng thời mở rộng dải tuyến tính của op-amp nên luôn nên mắc nhiều mạch đệm nối tiếp để tăng tổng độ lợi và khử hẳn điện dung ký sinh đầu vào
C. Với hồi tiếp âm, op-amp lý tưởng thỏa $V_+=V_-$ và dòng vào bằng 0; mạch đệm có trở kháng vào rất lớn, ra rất nhỏ giúp triệt tiêu hiệu ứng tải; op-amp thực có tích $\text{GBW}=G\cdot f_{-3\text{dB}}$ không đổi nên tăng độ lợi sẽ thu hẹp băng thông
D. Tăng độ lợi của op-amp thực tế làm tích độ lợi–băng thông tăng theo nên băng thông không bị thu hẹp khi làm việc ở độ lợi cao

**Câu 52.** Phát biểu nào dưới đây mô tả ĐÚNG về ba phi tuyến đặc trưng của cơ cấu chấp hành (vùng chết, bão hòa và độ rơ)?

A. Vùng chết gây khuếch đại tín hiệu nhỏ; bão hòa làm vòng kín hoạt động êm hơn; độ rơ bánh răng không ảnh hưởng tới độ chính xác vị trí tải
B. Vùng chết do ma sát tĩnh làm ngõ ra đứng yên với lệnh nhỏ; bão hòa khiến vòng kín tạm thành vòng hở gây windup; encoder gắn trục động cơ không thấy độ rơ trục tải
C. Độ rơ bánh răng là nguồn nhiễu ngẫu nhiên nên chỉ cần lọc trung bình là hết, còn vùng chết và bão hòa thì không thể khắc phục bằng mọi biện pháp bù vì chúng là tính chất tất yếu của kết cấu vật lý
D. Cả ba phi tuyến đều là tuyến tính hóa được nên không cần bất kỳ biện pháp bù thường trực nào mà hệ vẫn giữ độ chính xác vị trí cao

**Câu 53.** Trong chuỗi đo lường và xử lý tín hiệu điều khiển, tiêu chí phân biệt giữa cảm biến thụ động (passive sensor) và cảm biến chủ động (active sensor) là gì?

A. Cảm biến thụ động chỉ đo được đại lượng nhiệt độ ở dải thấp, còn cảm biến chủ động chỉ đo được các đại lượng cơ học như lực và gia tốc.
B. Cảm biến thụ động chỉ xuất ra tín hiệu số dạng xung vuông, còn cảm biến chủ động chỉ xuất ra tín hiệu tương tự dạng dòng điện chuẩn $4\text{–}20$ mA.
C. Cảm biến thụ động tự sinh ra tín hiệu điện không cần nguồn nuôi (như RTD, LVDT), còn cảm biến chủ động bắt buộc phải cấp dòng kích thích ngoài (như cặp nhiệt điện, áp điện).
D. Cảm biến thụ động đòi hỏi nguồn kích thích bên ngoài (như RTD, strain gauge, LVDT), còn cảm biến chủ động tự sinh ra tín hiệu điện (như cặp nhiệt điện, áp điện, photodiode).

**Câu 54.** Đối với một hệ thống tuyến tính không có cực nằm bên phải trục ảo (RHP) nhưng lại có cực nằm ngay trên trục ảo $j\omega$, phát biểu nào phân biệt đúng trạng thái ổn định biên (marginally stable) và không ổn định (unstable)?

A. Hệ ổn định biên chỉ khi không có điểm không nào trên trục ảo, còn hệ không ổn định bất kể cực trên trục ảo là đơn hay bội.
B. Hệ ổn định biên nếu mọi cực trên trục ảo đều là cực đơn, còn hệ trở nên không ổn định nếu xuất hiện cực bội trên trục ảo.
C. Hệ ổn định biên với mọi bậc bội của cực trên trục ảo, còn hệ chỉ không ổn định khi xuất hiện ít nhất một cực thực dương.
D. Hệ ổn định biên nếu các cực trên trục ảo là cực bội bậc chẵn, còn hệ trở nên không ổn định nếu tồn tại cực đơn tại gốc tọa độ.

**Câu 55.** Điều khiển hồi tiếp mang lại nhiều lợi ích nhưng cũng đi kèm các chi phí đánh đổi. Phương án nào dưới đây KHÔNG phải là một chi phí/đánh đổi của điều khiển hồi tiếp?

A. Khử sạch hoàn toàn nhiễu của toàn bộ hệ thống
B. Nguy cơ dao động hoặc mất ổn định nếu thiết kế kém
C. Tăng độ phức tạp và khối lượng phần cứng của hệ thống điều khiển
D. Cần thêm cảm biến, dây dẫn và chi phí bảo trì hệ

**Câu 56.** Xét ứng dụng thực tế, cặp thiết bị nào sau đây thể hiện đúng sự phân biệt giữa điều khiển vòng hở và điều khiển vòng kín?

A. Đèn giao thông chuyển màu theo chu kỳ cố định là vòng kín; bơm tăng áp giữ 4 bar là vòng hở
B. Máy điều hòa nhiệt độ phòng đặt 25°C là vòng hở; lò vi sóng chạy theo hẹn giờ cố định là vòng kín
C. Dây chuyền chiết rót định thời cố định là vòng kín; bồn nước duy trì mức 70% bằng cảm biến là vòng hở
D. Lò vi sóng chạy theo hẹn giờ cố định là vòng hở; hệ thống giữ tốc độ xe (cruise control) là vòng kín

**Câu 57.** Khi xây dựng mô hình phương trình vi phân cho các hệ thống vật lý (cơ, điện, nhiệt, lưu chất), nhóm định luật nền tảng nào thường được áp dụng?

A. Định luật Kepler, định luật bảo toàn điện tích, nguyên lý bất định và phép biến đổi Fourier
B. Định luật Coulomb, định luật cảm ứng từ Faraday, nguyên lý Doppler và quy tắc bàn tay trái
C. Định luật Newton, định luật Kirchhoff, định luật cân bằng năng lượng và cân bằng khối lượng
D. Định luật Hooke, định lý Pythagoras, định luật phản xạ ánh sáng và phương trình sóng âm

**Câu 58.** Khi dùng MATLAB để đo đặc tính tần số và các chỉ tiêu ổn định, cách truyền hàm truyền nào dưới đây là ĐÚNG theo bản chất từng lệnh?

A. Tất cả các lệnh đều bắt buộc truyền hàm truyền vòng kín vì chúng nội bộ tự tính vòng kín từ mẫu số
B. Đo GM/PM bằng `margin(sys)` với hệ hở, còn đo băng thông cần `bandwidth(feedback(sys,1))` với hệ kín
C. `margin(sys)` yêu cầu vòng kín còn `bandwidth(sys)` dùng vòng hở vì băng thông chỉ có nghĩa với hệ hở
D. Cả hai lệnh đều yêu cầu truyền đúng hàm truyền vòng hở, băng thông kín phải tự xác định thủ công

**Câu 59.** Khi động cơ DC nam châm vĩnh cửu được cấp điện áp không đổi $V$ và tải cơ trên trục tăng dần từ không tải lên đến kẹt trục, đại lượng nào biến đổi đúng theo mô hình điện–cơ?

A. Tốc độ giảm tuyến tính từ $\omega_0 = V/k_e$ về $0$, còn dòng và mô-men tăng tới $T_{\text{stall}} = k_t V/R$
B. Mô-men phát ra giảm tuyến tính về $0$ khi tốc độ giảm vì hằng số thời gian cơ $\tau_m = JR/k^2$ triệt tiêu toàn bộ từ thông
C. Hiệu suất chuyển đổi điện–cơ đạt cực đại tại trạng thái kẹt trục vì toàn bộ điện năng được chuyển hóa thành mô-men cơ hữu ích
D. Tốc độ góc tăng dần theo mô-men tải nhờ sức phản điện động $k_e\omega$ giảm mạnh, làm dòng điện qua cuộn dây luôn giữ không đổi

**Câu 60.** Trong miền $s$, phép thay $s$ bằng $s+a$ trong $F(s)$ cho tác dụng gì trên thời gian và trên mặt phẳng phức?

A. Trễ tín hiệu thời gian một khoảng $a$, mô phỏng trễ thuần của cảm biến và kênh truyền
B. Đưa hệ thống từ tuyến tính sang phi tuyến trong miền tần số
C. Nhân hàm thời gian với $e^{-at}$, dịch toàn bộ cực sang trái một khoảng $a$
D. Phản xạ toàn bộ các cực của hệ qua trục ảo của mặt phẳng phức

**Câu 61.** Trong đại số sơ đồ khối (Block diagram algebra), thao tác biến đổi nào sau đây bảo toàn đúng quan hệ tín hiệu tương đương?

A. Dời khối $G(s)$ lùi ra trước điểm rẽ nhánh thì đặt thêm khối $G(s)$ trên nhánh chính còn lại
B. Dời khối $G(s)$ lùi ra trước bộ cộng thì nhân thêm khối $1/G(s)$ trên nhánh tín hiệu còn lại
C. Dời khối $G(s)$ tiến ra sau bộ cộng thì nhân thêm khối $G(s)$ trên nhánh tín hiệu còn lại
D. Dời khối $G(s)$ tiến ra sau điểm rẽ nhánh thì nhân bản thêm khối $G(s)$ trên nhánh rẽ đó

**Câu 62.** Khi thiết kế mạch lọc thông thấp RC chống chồng phổ (anti-aliasing filter) trước ADC với tần số vòng lặp $f_{\text{loop}}$ và tần số lấy mẫu $f_s$, vì sao cần thỏa điều kiện $5f_{\text{loop}} \le f_c \le f_s/2$?

A. Để biến bộ lọc tương tự RC thành bộ lọc thông cao có độ dốc $-40\text{ dB/dec}$, qua đó loại bỏ hoàn toàn điện áp lệch một chiều trước khi vào ADC
B. Giữ tín hiệu điều khiển hữu ích đồng thời suy giảm nhiễu trên ngưỡng Nyquist $f_s/2$ trước lấy mẫu, tránh gập phổ không thể lọc số
C. Để triệt tiêu sai số lượng tử hóa RMS $q/\sqrt{12}$ mà không làm thay đổi góc pha của tín hiệu tại tần số cắt $f_c$
D. Để ép mọi nhiễu có tần số vượt quá $f_s/2$ gập về tần số $f_a = |f - nf_s|$ rồi dùng bộ lọc trung bình trượt phía sau khôi phục lại tín hiệu gốc

**Câu 63.** Trong bộ điều khiển PID dạng song song, ba thành tố tỷ lệ (P), tích phân (I) và vi phân (D) tác động dựa trên thông tin sai lệch $e(t)$ theo thứ tự tương ứng nào?

A. Sai lệch tức thời hiện tại, sai lệch tích lũy quá khứ và tốc độ thay đổi sai lệch
B. Tốc độ thay đổi sai lệch, sai lệch tức thời hiện tại và sai lệch tích lũy quá khứ
C. Sai lệch tích lũy quá khứ, sai lệch tức thời hiện tại và tốc độ thay đổi sai lệch
D. Sai lệch tức thời hiện tại, tốc độ thay đổi sai lệch và sai lệch tích lũy quá khứ

**Câu 64.** Khi phân biệt điều khiển tuần tự theo thời gian (time-driven) và theo sự kiện (event-driven), nhận định nào sau đây là chính xác nhất?

A. Cả hai cơ chế đều bỏ qua bộ định thời giám sát vì mọi bước chuyển đều xảy ra tức thời khi kích hoạt
B. Theo sự kiện chạy theo chu kỳ cố định, còn theo thời gian chỉ chờ tín hiệu cảm biến ngoài thay đổi
C. Theo thời gian luôn yêu cầu cảm biến xác nhận cơ khí trước khi bắt đầu đếm khoảng định thời cố định
D. Theo thời gian dựa vào định thời cố định, còn theo sự kiện chờ điều kiện thực tế kèm quá thời gian

**Câu 65.** Nhận định nào phân biệt chính xác nhất giữa nhiễu tác động (Disturbance) và nhiễu đo (Measurement Noise) trong hệ thống điều khiển?

A. Cả Disturbance lẫn Noise đều tác động duy nhất lên ngõ ra bộ điều khiển và đều bắt nguồn từ dây dẫn tín hiệu
B. Noise luôn xuất hiện khi có gió hoặc đường dốc; Disturbance chỉ phát sinh khi rung động tác động vào mạch đo
C. Disturbance ảnh hưởng trực tiếp đến quá trình (Plant); Noise làm sai lệch thông tin ta đo được từ cảm biến
D. Disturbance thâm nhập vào cảm biến do nhiễu điện từ (EMI); Noise thâm nhập vào đối tượng do tải trọng đổi

**Câu 66.** Bộ lệnh MATLAB nào dưới đây được ghép ĐÚNG với chức năng của nó?

A. `impulse(G)` trả về tham số hàm truyền; `series()` vẽ đáp ứng xung
B. `pole(G)` vẽ quỹ đạo nghiệm số (root locus) của hệ kín; `pzmap(G)` tính đáp ứng nấc và thông số quá độ của hệ
C. `stepinfo(G)` tìm các cực của hệ; `feedback()` tính điểm không hệ kín
D. `pole(G)`, `zero(G)`, `pzmap(G)` tìm và vẽ cực–không; `stepinfo(G)` trích thông số quá độ

**Câu 67.** Khi bỏ qua điện cảm nhỏ của cuộn dây phần ứng, mô hình điện – cơ của động cơ DC một chiều có thể rút gọn về dạng nào?

A. Phương trình vi phân bậc hai có chứa đạo hàm kép của $\omega$
B. Phương trình vi phân bậc một dạng $\tau\dot{\omega}+\omega=Ku$
C. Phương trình đại số thuần túy không chứa động học hệ
D. Phương trình bậc hai với hai nghiệm phức theo biến tốc độ góc $\omega$

**Câu 68.** Trong bảng Routh, khi xuất hiện một hàng toàn số $0$, ta lập đa thức phụ $A(s)$ từ hàng ngay phía trên và thay hàng toàn $0$ bằng đạo hàm $dA/ds$. Các nghiệm của phương trình $A(s) = 0$ mang ý nghĩa gì?

A. Chúng cho biết vị trí các cực trội nằm ở nửa trái nhưng có hệ số tắt dần lớn hơn một không thể bỏ qua.
B. Chúng luôn biểu diễn các cực thực âm nằm gần gốc tọa độ và đảm bảo hệ thống vẫn ổn định tiệm cận.
C. Chúng chỉ là các điểm không ẩn của hàm truyền vòng hở được tạo ra do phép tính rút gọn trong bảng Routh.
D. Chúng biểu diễn các cặp nghiệm đối xứng qua gốc tọa độ như trên trục ảo $j\omega$ hoặc cặp nghiệm thực đối dấu.

**Câu 69.** Phương pháp So khớp hệ số (Coefficient Matching) dùng để chọn thông số bộ điều khiển gồm ba bước đại số theo thứ tự nào?

A. Viết PT đặc trưng vòng kín → giải hệ tìm thông số → đồng nhất từng lũy thừa của $s$ với đa thức mục tiêu
B. Giải hệ phương trình tìm thông số → viết PT đặc trưng chứa ẩn → đồng nhất hệ số với đa thức mong muốn
C. Đồng nhất hệ số từng lũy thừa của $s$ → giải hệ tìm thông số → viết PT đặc trưng chứa ẩn cần thiết
D. Viết PT đặc trưng chứa ẩn → đồng nhất hệ số với đa thức mong muốn → giải hệ phương trình tuyến tính

**Câu 70.** Khi phân tích và thiết kế hệ điều khiển, phát biểu nào dưới đây mô tả ĐÚNG một ưu điểm của phân tích miền tần số so với phân tích miền thời gian?

A. Đo được đặc tính tần số ngay trên hệ thật bằng phép quét sin mà không cần mô hình toán chính xác
B. Thay thế vĩnh viễn mọi phân tích miền thời gian vì các chỉ tiêu quá độ không còn mang ý nghĩa nữa
C. Bảo đảm hệ luôn có vọt lố bằng không ở mọi điều kiện hoạt động của cơ cấu chấp hành bên ngoài
D. Loại bỏ hoàn toàn nhu cầu đánh giá độ ổn định của hệ thống kín trong suốt quá trình thiết kế hệ

**Câu 71.** Ở mạch robot dò line không dùng vi điều khiển, mô tả nào dưới đây nói ĐÚNG về việc dùng transistor PNP để lái động cơ?

A. Nền trắng phản xạ hồng ngoại mạnh cho mức $V$ cao, vạch đen cho $V$ thấp; qua Schmitt đảo thì nền trắng ra mức HIGH, còn PNP dẫn khi cực B mức HIGH nên phải gắn thêm cổng đảo rời trước cực B
B. Vạch đen phản xạ mạnh nhất nên cho mức cảm biến cao nhất, còn PNP dẫn khi cực B mức cao nên đen bật động cơ
C. Mạch dùng transistor NPN dẫn khi cực B thấp nên động cơ bật khi robot đứng trên vạch đen và tắt khi gặp nền trắng
D. Nền trắng cho mức cảm biến cao, vạch đen cho mức thấp; qua Schmitt đảo, PNP dẫn khi cực B LOW nên trắng bật động cơ

**Câu 72.** So sánh Relay cơ, Contactor và SSR (bán dẫn), phát biểu nào dưới đây về cách chọn phần tử đóng cắt là ĐÚNG?

A. SSR tổn hao công suất bằng không vì là linh kiện bán dẫn lý tưởng nên không cần tản nhiệt kể cả khi đóng cắt dòng tải lớn liên tục
B. Relay cơ đóng cắt nhanh hơn hẳn SSR và tuổi thọ tiếp điểm dài hơn nên lò nhiệt đóng cắt tần suất cao bắt buộc phải chọn relay cơ, hơn nữa điện trở tiếp điểm bằng không nên không bao giờ tỏa nhiệt khi mang dòng tải lớn
C. Contactor chuyên dùng cho tải một chiều công suất nhỏ vì chúng có tần số đóng cắt cao hơn hẳn relay cơ và SSR trong công nghiệp
D. Relay cơ sụt áp tiếp điểm thấp ($P=I^2R$) nhưng ồn, chậm, mòn; SSR sụt áp $\approx 1.2\text{ V}$ cần tản nhiệt nhưng cắt nhanh, êm; tần số cao chọn SSR, dòng lớn ít đóng cắt chọn relay/contactor

**Câu 73.** Điểm khác biệt cốt lõi giữa logic tổ hợp (combinational logic) và logic tuần tự (sequential logic) trong hệ điều khiển rời rạc là gì?

A. Logic tổ hợp chỉ dùng điện áp xoay chiều, còn logic tuần tự chỉ dùng tín hiệu tương tự liên tục
B. Logic tổ hợp không nhớ, chỉ phụ thuộc đầu vào; logic tuần tự xét cả trạng thái hiện tại
C. Logic tổ hợp điều khiển được động cơ bước, còn logic tuần tự không thể xuất lệnh tới van điện từ
D. Logic tổ hợp cần lưu trữ trạng thái quá khứ, còn logic tuần tự chỉ phụ thuộc đầu vào tức thời

**Câu 74.** Một hệ điều khiển có cực thực nằm ở nửa dương của trục thực mặt phẳng $s$. Đáp ứng tự nhiên của hệ có dạng gì?

A. Tăng theo hàm mũ không giới hạn khi thời gian tăng
B. Suy giảm theo hàm mũ và tiến dần về không
C. Dao động điều hòa với biên độ không đổi theo thời gian
D. Dao động tắt dần theo hàm mũ suy giảm

**Câu 75.** Khi bổ sung thành tố tích phân (I) vào bộ điều khiển tỷ lệ (P), hệ thống kín thường đạt được lợi ích và phải đánh đổi điều gì?

A. Tăng hệ số giảm chấn nhanh chóng nhưng hoàn toàn không cải thiện sai lệch xác lập
B. Triệt tiêu sai lệch xác lập nhưng dễ tăng độ vọt lố, đáp ứng chậm và gặp bão hòa tích phân
C. Giảm mạnh độ vọt lố và ổn định nhanh hơn nhưng luôn để lại sai lệch xác lập hữu hạn
D. Loại bỏ nhiễu đo tần số cao hiệu quả nhưng làm sai lệch xác lập tăng lên vô hạn

**Câu 76.** Trong MATLAB, biểu thức nào dưới đây kiểm tra được mọi nghiệm của đa thức mẫu số đều nằm trong nửa trái mặt phẳng phức (LHP mở)?

A. `any(imag(roots(den)) == 0)`
B. `all(abs(roots(den)) > 1)`
C. `all(real(roots(den)) < 0)`
D. `all(real(roots(den)) >= 0)`

**Câu 77.** Khi rời rạc hóa phương trình hệ bậc nhất $\tau\dot{y}(t) + y(t) = Ku(t)$ bằng phương pháp Euler để mô phỏng với bước thời gian `dt`, biểu thức cập nhật trạng thái nào là đúng?

A. `y(k+1) = y(k) + dt*(K*u - y(k))*tau;` vì đạo hàm xấp xỉ tiến phải được nhân trực tiếp với hằng số thời gian
B. `y(k+1) = y(k) + dt*(K*u - y(k))/tau;` vì đạo hàm được rút ra dưới dạng $\dot{y} = (Ku - y)/\tau$ rồi nhân với `dt`
C. `y(k+1) = K*u + dt*(y(k) - K*u)/tau;` vì giá trị xác lập $Ku$ luôn đóng vai trò trạng thái khởi đầu của bước lặp
D. `y(k+1) = y(k) + dt*(y(k) - K*u)/tau;` vì biến thiên ngõ ra luôn tỉ lệ nghịch với tín hiệu điều khiển vào

**Câu 78.** Tại sao tầng lái công suất điều chế độ rộng xung (PWM switching) có hiệu suất cao hơn hẳn tầng lái tuyến tính (linear) khi cấp áp trung bình thấp cho tải?

A. Trong chế độ PWM, năng lượng điện cảm được chuyển ngược thành công suất nhiệt cố định $(V_s - V_m)I$ giúp bỏ qua bộ tản nhiệt
B. Ở chế độ PWM, transistor chuyển giữa đóng hoàn toàn và ngắt hoàn toàn nên giảm mạnh tổn hao $V \cdot I$ trên khóa
C. Trong chế độ tuyến tính, transistor luôn dẫn bão hòa nên không có sụt áp nhưng lại bị tổn hao do dòng điện rò tần số cao
D. Trong chế độ tuyến tính, giá trị điện áp trung bình trên tải luôn bằng đúng $DV_s$ nhưng dòng qua tải bị triệt tiêu khi $D = 0.5$

**Câu 79.** Với cảm biến có động học bậc một hằng số thời gian $\tau$, yêu cầu chọn băng thông cảm biến $\text{BW}_{\text{sensor}} \ge 5\text{–}10\times f_{\text{loop}}$ nhằm đáp ứng yêu cầu kỹ thuật nào?

A. Giảm độ lợi tĩnh của cảm biến về đúng bằng $0.707$ để tín hiệu đo không bị bão hòa khi vượt thang đo tối đa
B. Triệt tiêu hoàn toàn sai số lượng tử hóa của bộ chuyển đổi ADC mà không cần tăng số bit phân giải $N$
C. Đảm bảo cảm biến đáp ứng đủ nhanh để tránh gây trễ pha và suy giảm biên độ tín hiệu phản hồi trong dải tần làm việc
D. Tự động tạo ra thời gian lên $t_r \approx 4\tau$ và thời gian xác lập $t_s \approx 2.2\tau$ để ổn định vòng lặp kín

**Câu 80.** Trình tự vận hành cơ bản của một hệ thống điều khiển tự động diễn ra theo thứ tự nào sau đây?

A. So sánh → Tác động → Đo lường → Quyết định (Compare → Act → Measure → Decide)
B. Quyết định → Đo lường → Tác động → So sánh (Decide → Measure → Act → Compare)
C. Đo lường → So sánh → Quyết định → Tác động (Measure → Compare → Decide → Act)
D. Tác động → Đo lường → Quyết định → So sánh (Act → Measure → Decide → Compare)

**Câu 81.** Đối với lò nhiệt bậc một điều khiển On-Off có dải trễ $W$, khi hệ thống có thêm thời gian trễ tác động $t_d$, chu trình giới hạn (limit cycle) biến đổi như thế nào?

A. Thời gian trễ $t_d$ làm nhiệt độ vượt thêm $\Delta T$ ngoài mỗi ngưỡng nên biên độ dao động đỉnh–đỉnh nới rộng thành $W + 2\Delta T$
B. Thời gian trễ $t_d$ tự động triệt tiêu biên độ dao động xuống $0$ vì lò nhiệt giữ cân bằng tại $T_\infty = T_a + K$
C. Biên độ dao động đỉnh–đỉnh luôn cố định đúng bằng $W$ và không bao giờ phụ thuộc vào thời gian trễ $t_d$ hay hằng số thời gian $\tau$
D. Thời gian trễ $t_d$ chỉ làm tăng gấp đôi hệ số $K = R_{\text{th}}P$ mà không làm thay đổi nhiệt độ cực đại hoặc cực tiểu của lò

**Câu 82.** Cặp ghép nối bộ điều khiển → mạch giao tiếp công suất (Power Interface) → cơ cấu chấp hành nào sau đây là phù hợp?

A. Vi điều khiển Arduino/MCU → rơ-le bán dẫn (SSR) → động cơ servo
B. PLC → bộ điều khiển Servo Drive → van điện từ kết hợp xy-lanh
C. PLC → bộ biến tần (VFD/Inverter) → động cơ xoay chiều AC
D. Bộ điều khiển chuyển động → cầu H (H-Bridge) → thanh điện trở nhiệt

**Câu 83.** Nguyên lý của phương pháp phân tích phân thức tối giản (partial fraction expansion) để biến đổi Laplace ngược hàm phân thức hữu tỷ hợp thức chặt (bậc tử nhỏ hơn bậc mẫu) là gì?

A. Phân tích mẫu thành nhân tử, tách thành tổng phân thức đơn giản, giải hệ số và tra bảng
B. Nhân hai vế với đa thức mẫu rồi thế nghiệm của đa thức tử số vào
C. Thay $s=j\omega$ rồi dùng biến đổi Fourier ngược để phục hồi tín hiệu
D. Áp dụng quy tắc L'Hôpital đạo hàm tử và mẫu nhiều lần rồi tra trực tiếp bảng Laplace ngược

**Câu 84.** Phát biểu nào dưới đây về sơ đồ khối (block diagram) là ĐÚNG?

A. Sơ đồ khối thể hiện đầy đủ dây nối vật lý và kích thước hình học thật của hệ thống
B. Sơ đồ khối bắt buộc phải dùng hàm truyền cho mọi phần tử của hệ thống
C. Sơ đồ khối chỉ áp dụng được cho hệ liên tục, không dùng cho hệ rời rạc
D. Sơ đồ khối chỉ mô tả chức năng và dòng tín hiệu, không thể hiện kết nối vật lý

**Câu 85.** Khi chồng chất đường tiệm cận pha cho hệ có nhiều tần số gãy đơn, mỗi tần số gãy $\omega_i$ tác động thế nào lên đồ thị pha tổng?

A. Làm pha thay đổi tức thời $90^\circ$ đúng tại $\omega_i$ và giữ nguyên tuyệt đối ở hai phía của tần số đó, không cần bất kỳ mốc trung gian nào
B. Tạo mốc đổi dốc tại $\omega_i/10$ và $10\omega_i$; giữa hai mốc đó pha nội suy tuyến tính theo logarit tần số
C. Chỉ ảnh hưởng đến đường biên độ chứ không ảnh hưởng đường pha vì pha được cộng theo tuyến tính
D. Tạo đúng một mốc đổi dốc tại $\omega_i$ còn hai mốc biên còn lại phải tự suy ra từ đường tiệm cận biên độ

**Câu 86.** Khi ánh xạ các chỉ tiêu thiết kế miền thời gian ($POT \le POT_{\max}$, $t_r \le t_{r,\max}$, $t_s \le t_{s,\max}$) sang miền đặt cực khả thi trên mặt phẳng phức $s$, tương ứng hình học nào sau đây là đúng?

A. Giới hạn $POT$ tạo miền nón góc $|\theta| \le \arccos(\zeta_{\min})$, giới hạn $t_r$ tạo miền bên ngoài vòng tròn bán kính $\omega_{n,\min}$, còn giới hạn $t_s$ tạo nửa mặt phẳng bên trái đường thẳng đứng $\operatorname{Re}(s) \le -4/t_{s,\max}$.
B. Giới hạn $POT$ tạo bên ngoài vòng tròn bán kính $\omega_n$, giới hạn $t_r$ tạo đường thẳng đứng $\operatorname{Re}(s) \le -4/t_s$, còn giới hạn $t_s$ tạo miền nón góc $|\theta| \le \arccos(\zeta_{\min})$.
C. Giới hạn $POT$ tạo đường thẳng đứng $\operatorname{Re}(s) \le -4/t_s$, giới hạn $t_r$ tạo nón góc $|\theta|$, còn giới hạn $t_s$ tạo bên ngoài vòng tròn bán kính $\omega_n$.
D. Giới hạn $POT$ tạo đường thẳng ngang theo trục ảo, giới hạn $t_r$ tạo bên trong vòng tròn bán kính $\omega_n$, còn giới hạn $t_s$ tạo miền nằm gần trục ảo nhất có thể.

**Câu 87.** Cặp biến đổi Laplace nào dưới đây được ghép SAI?

A. Hàm mũ suy giảm $e^{-at}$ — biến đổi là $1/(s+a)$
B. Hàm dốc $t$ — biến đổi là $1/s^2$
C. Hàm nấc đơn vị $u(t)$ — biến đổi là $1/s$, tương ứng tín hiệu bật/tắt tức thời
D. Hàm sin $\sin(\omega t)$ — biến đổi là $s/(s^2+\omega^2)$

**Câu 88.** Về vai trò của giao diện người–máy (HMI) trong hệ điều khiển tuần tự, phát biểu nào dưới đây ĐÚNG?

A. HMI điều khiển trực tiếp cơ cấu chấp hành không qua bộ điều khiển
B. HMI chỉ cấp tín hiệu đầu vào để bộ điều khiển đọc, không tự quyết định trình tự
C. Mỗi cơ cấu chấp hành được điều khiển bởi nhiều bit ngõ ra cùng lúc để tăng tốc độ
D. HMI tự quyết định thứ tự các bước của quy trình và ra lệnh trực tiếp cho cơ cấu chấp hành

**Câu 89.** Phát biểu nào dưới đây về kiến trúc hệ truyền động điện cơ và việc chọn công suất cơ cấu chấp hành là ĐÚNG?

A. Cơ cấu chấp hành làm việc trong vùng tuyến tính hoàn hảo nên không bao giờ tổn hao công suất, do đó không cần hệ số dự phòng khi chọn công suất và hiệu suất mạch lái luôn bằng một bất kể tải
B. Vi điều khiển có trở kháng ra nhỏ nên có thể đấu trực tiếp ngõ ra MCU vào đầu nối động cơ mà không cần mạch lái công suất trung gian
C. Tách riêng đường tín hiệu điều khiển công suất nhỏ và đường công suất; hộp truyền động thích nghi tốc độ/mô-men; chọn công suất cần dự phòng 30–50%
D. Mọi phần năng lượng tổn hao của hệ đều được hoàn lưu ngược về nguồn nhờ mạch hồi tiếp nên hệ truyền động luôn có hiệu suất bằng một

**Câu 90.** Xét hàm truyền hữu tỷ có bậc đa thức tử số là $m$ và bậc đa thức mẫu số là $n$. Phân loại tính hợp thức (properness) và tính khả thi vật lý nào sau đây là chính xác?

A. Khi $m=n$ hệ không hợp thức (improper) nên tuyệt đối không thể chế tạo hay mô phỏng nhân quả được
B. Khi $m>n$ hệ được xem là hợp thức (proper) và luôn khả thi vật lý nhờ đáp ứng cực nhanh ở tần số cao
C. Khi $m<n$ hệ chỉ hợp thức yếu nên kém khả thi hơn trường hợp $m>n$ trong các ứng dụng kỹ thuật thực
D. Khi $m\le n$ hệ hợp thức và khả thi ($m<n$: strictly proper); khi $m>n$ hệ không hợp thức, bất khả thi

**Câu 91.** Trong MATLAB, lệnh nào được dùng để giữ đồ thị hiện hành nhằm vẽ chồng thêm một đường cong mới lên trên mà không xóa đường cũ?

A. `hold on` dùng để giữ đồ thị hiện hành khi vẽ thêm đường mới
B. `grid on` dùng để bật lưới ô trợ giúp cho việc đọc giá trị đồ thị hai chiều
C. `legend` dùng để gán chú thích phân biệt cho từng đường cong đã vẽ
D. `linspace` dùng để tạo vector giá trị cách đều giữa hai mốc cho trước

**Câu 92.** Cặp biến thao tác và biến điều khiển nào dưới đây bị ghép KHÔNG đúng?

A. Bồn chứa nước: lưu lượng nước vào — mực nước duy trì trong bồn
B. Động cơ điện một chiều: điện áp đặt vào — tốc độ quay của rôto động cơ
C. Lò nhiệt: mức nhiệt độ đạt được — công suất gia nhiệt cung cấp
D. Bàn máy CNC: mô-men động cơ cung cấp — vị trí đầu cắt đạt được

**Câu 93.** Bản chất của hồi tiếp (feedback) trong một hệ điều khiển là gì?

A. Tăng công suất tín hiệu điều khiển trước khi đưa tới cơ cấu chấp hành
B. Dự đoán trước mọi nhiễu tác động vào hệ thống rồi chủ động bù đắp sai số từ trước khi nhiễu thực sự xảy ra
C. Đo ngõ ra của hệ và dùng chính kết quả đo đó để quyết định hành động điều khiển
D. Giới hạn biên độ dao động của hệ trong mọi điều kiện làm việc

**Câu 94.** Khi mô phỏng số hệ bậc một bằng phương pháp Euler, nhận định nào dưới đây ĐÚNG?

A. Tăng `dt` làm tăng sai số xấp xỉ; đổi $\tau$ làm đổi tốc độ hội tụ
B. Tăng bước thời gian `dt` làm kết quả mô phỏng sát với nghiệm thật hơn
C. Thay đổi hằng số thời gian $\tau$ chỉ làm đổi biên độ xác lập đáp ứng
D. Thay đổi hệ số khuếch đại $K$ làm đổi tốc độ hội tụ của đáp ứng

**Câu 95.** Ở hệ thống bậc hai chuẩn có tần số tự nhiên $\omega_n > 0$, trường hợp nào sau đây mô tả đúng mối liên hệ giữa hệ số tắt dần $\zeta$ (damping ratio) và kiểu đáp ứng quá độ?

A. Khi $\zeta = 0$ hệ tắt dần tới hạn, khi $0 < \zeta < 1$ hệ quá tới hạn, khi $\zeta = 1$ hệ chưa tắt dần và khi $\zeta > 1$ hệ dao động duy trì.
B. Khi $\zeta = 0$ hệ mất ổn định biên dương, khi $0 < \zeta < 1$ hệ quá tới hạn, khi $\zeta = 1$ hệ dưới tới hạn và khi $\zeta > 1$ hệ chưa tắt dần.
C. Khi $\zeta = 0$ hệ chưa tắt dần, khi $0 < \zeta < 1$ hệ tắt dần dưới tới hạn, khi $\zeta = 1$ hệ tắt dần tới hạn và khi $\zeta > 1$ hệ quá tới hạn.
D. Khi $\zeta = 0$ hệ quá tới hạn, khi $0 < \zeta < 1$ hệ tắt dần tới hạn, khi $\zeta = 1$ hệ dao động tắt dần và khi $\zeta > 1$ hệ mất ổn định.

**Câu 96.** Trong hệ thống đo lường công nghiệp truyền tín hiệu đi xa, vì sao chuẩn dòng điện $4\text{–}20\text{ mA}$ thường được ưu tiên hơn chuẩn điện áp $0\text{–}10\text{ V}$?

A. Cho phép phát hiện sự cố đứt dây nhờ mức $0\text{ mA}$ và ít suy giảm biên độ do điện trở đường dây dài
B. Giảm điện áp nguồn nuôi cảm biến xuống $0\text{ V}$ và giúp tín hiệu tự tuyến tính hóa khi đo phi tuyến
C. Cho phép cấp nguồn trực tiếp cho động cơ công suất lớn mà không cần thêm mạch khuếch đại dòng điện
D. Giúp tăng trực tiếp tốc độ lấy mẫu của bộ chuyển đổi ADC và loại bỏ hoàn toàn điện trở tải đầu thu

**Câu 97.** Phát biểu nào sau đây phản ánh đúng bản chất và các cặp thông số đặc trưng của hai phương pháp chỉnh định Ziegler–Nichols (1942)?

A. Áp dụng duy nhất cho khâu P thuần túy để ổn định nhanh, dùng $(K, T)$ ở vòng hở và $(K_p, T_i)$ ở vòng kín
B. Cho điểm khởi đầu thực nghiệm (vọt lố 20–40%), dùng $(R, L)$ vòng hở và $(K_u, P_u)$ vòng kín
C. Đảm bảo triệt tiêu hoàn toàn dao động ngay lần đầu, dùng $(R, L)$ cho hệ vòng kín và $(K_u, P_u)$ cho hệ vòng hở
D. Cho bộ thông số tối ưu tuyệt đối với độ vọt lố dưới 5%, dựa trên $(K_u, P_u)$ ở vòng hở và $(R, L)$ ở vòng kín

**Câu 98.** Lò nhiệt bậc 1 $\tau\dot{T}=-(T-T_a)+Ku$ hoạt động dưới điều khiển On-Off có trễ. Phát biểu nào dưới đây về nhánh gia nhiệt và nhánh làm nguội là ĐÚNG?

A. Nhánh gia nhiệt có hằng số thời gian lớn hơn hẳn nhánh nguội vì điện trở dẫn nhiệt chỉ tác động một chiều khi cấp nhiệt, nên chu trình không đối xứng rõ rệt
B. Nhánh nguội tuyến tính hoàn toàn trong khi nhánh gia nhiệt tiến hàm mũ, nên chu trình giới hạn không tồn tại
C. Cả hai nhánh tiến theo hàm mũ với cùng hằng số thời gian $\tau=R_{th}C$; sau khởi động vào chu trình giới hạn, với $W$ nhỏ chu kỳ tỷ lệ thuận $W$
D. Cả hai nhánh đều có hằng số thời gian không đổi nhưng chu kỳ chu trình giới hạn luôn bằng nhau không phụ thuộc $W$

**Câu 99.** Với hàm truyền dạng Bode chuẩn $G(s) = K\dfrac{s^m \prod(1+s/\omega_{z_i})}{s^n \prod(1+s/\omega_{p_j})}$, đường tiệm cận ban đầu (tạo bởi hằng số $K$ và các thừa số tại gốc $s^m/s^n$) được xác định như thế nào?

A. Đường thẳng qua $(\omega = 1, 20\log_{10}|K|)$ và $(\omega = 10, 20\log_{10}|K| + 20(m - n))$, độ dốc $20(m - n)$ dB/dec.
B. Đường thẳng nằm ngang tại mức $20\log_{10}|K|$ dB cho tới khi gặp $\omega = 1$, sau đó nhảy bậc đứng một đoạn bằng $20(m - n)$ dB.
C. Đường thẳng đi qua điểm $(\omega = 1, |K|)$ và đổi độ dốc tại $\omega = 10$ thành giá trị $20(n - m)$ dB/dec theo bậc tương đối dương.
D. Đường thẳng đi qua điểm $(\omega = 0, 20\log_{10}|K|)$ và luôn có độ dốc cố định bằng $-20(m + n)$ dB/dec bất kể giá trị $m$ hay $n$.

**Câu 100.** Giữ nguyên hệ số giảm chấn $\zeta$ và tăng tần số tự nhiên $\omega_n$ của hệ bậc hai, điều gì xảy ra với đáp ứng quá độ và cái giá phải trả?

A. Chỉ $POT$ thay đổi còn $t_s, t_r$ không đổi, vì cả ba chỉ tiêu đều phụ thuộc độc lập vào $\zeta$
B. $t_s$ và $t_r$ bị kéo dài ra nhưng nỗ lực điều khiển và băng thông của hệ được giữ nguyên
C. Đáp ứng không thay đổi gì vì $\omega_n$ chỉ ảnh hưởng đến độ ổn định chứ không ảnh hưởng tốc độ
D. $t_s$ và $t_r$ được rút ngắn nhưng phải đánh đổi bằng nỗ lực điều khiển và băng thông lớn hơn

---

## PHẦN III: CÂU HỎI LÝ THUYẾT (CÂU 101 – CÂU 150)

**Câu 101.** Nhân tử tại gốc tọa độ $(j\omega)^N$ hoặc $1/(j\omega)^N$ trên đồ thị Bode có đặc điểm biên độ–pha nào dưới đây?

A. Có đúng một tần số gãy hữu hạn tại đó biên độ chuyển dốc còn pha thay đổi bật bậc tức thì, nên thực tế phải vẽ bổ sung đường pha chính xác bên cạnh đường tiệm cận
B. Cả biên độ lẫn pha đều thay đổi tại tần số gãy bằng tần số tự nhiên của hệ kín tương ứng với nó
C. Đường biên độ có tần số gãy bằng $1\text{ rad/s}$ nhưng đường pha luôn nằm ngang bằng không trên toàn trục
D. Không có tần số gãy hữu hạn, biên độ dốc $\pm 20N\text{ dB/dec}$ cắt mức $0\text{ dB}$ tại $\omega=1\text{ rad/s}$, pha phẳng $\pm 90^\circ N$

**Câu 102.** So sánh hai phương pháp đo dòng điện bằng điện trở shunt và cảm biến hiệu ứng Hall, phát biểu nào dưới đây là ĐÚNG?

A. Shunt đơn giản nhưng sinh tổn hao $I^2R_{sh}$ và không cách ly điện; Hall (như ACS712 nguồn 5 V) cách ly hoàn toàn, đặt điểm 0 A ở 2.5 V để đo hai chiều
B. Cả hai phương pháp đo đều sinh tổn hao nối tiếp y hệt nhau trên mạch lực nên việc chọn cái nào chỉ phụ thuộc vào giá thành linh kiện và diện tích mạch in
C. Điện trở shunt cách ly điện hoàn toàn giữa mạch lực và mạch đo nên an toàn hơn hẳn cảm biến Hall
D. Cảm biến Hall không gây tổn hao nhưng bắt buộc phải mắc nối tiếp công suất lớn nên vẫn sinh nhiệt $I^2R$

**Câu 103.** Khi dùng transistor đóng cắt dòng điện qua cuộn dây động cơ DC hoặc relay, diode dập xung ngược (flyback diode) bảo vệ linh kiện theo cơ chế nào?

A. Tạo đường dẫn khép kín để dòng điện cảm tiếp tục xả dần khi khóa mở, giúp kẹp đỉnh áp ngược quanh mức $V_s + V_D$
B. Biến đổi xung PWM tần số cao thành điện áp một chiều phẳng tuyệt đối mà không cần đến mạch lọc thông thấp RC
C. Ngăn chặn toàn bộ dòng điện một chiều chạy vào cuộn dây khi mới đóng khóa nhằm giảm nhiệt lượng tiêu tán lúc khởi động
D. Tăng tốc độ giảm dòng $di/dt$ lên cực đại để sinh ra điện áp ngược cao hơn gấp nhiều lần so với nguồn cấp $V_s$

**Câu 104.** Trong cách vẽ biểu đồ Bode chuẩn, việc dùng thang dB kết hợp hệ số độ lợi $K$ (với cả trường hợp $K > 0$ và $K < 0$) có ý nghĩa nào sau đây?

A. Thang dB biến phép nhân các nhân tử hàm truyền thành phép cộng biên độ, và khi $K < 0$ đường biên độ bằng $20\log_{10}|K|$ dB kèm pha $\pm 180^\circ$.
B. Thang dB giữ nguyên đồ thị tuyến tính không đổi, và dấu của $K$ không gây ra bất kỳ sự thay đổi nào trên cả đường biên độ lẫn đường pha.
C. Thang dB biến phép cộng các nhân tử hàm truyền thành phép nhân độ dốc, và khi $K < 0$ đường biên độ mang giá trị âm $-20\log_{10}|K|$ dB kèm pha $0^\circ$.
D. Thang dB chỉ áp dụng được khi mọi cực và không đều thực dương, còn nếu $K < 0$ ta phải bỏ qua hằng số $K$ trước khi tính độ dịch pha.

**Câu 105.** Theo tính chất tích chập (convolution) của biến đổi Laplace, phép nhân đại số $F(s)G(s)$ trong miền $s$ tương ứng với phép toán nào giữa $f(t)$ và $g(t)$ trong miền thời gian?

A. Phép cộng tuyến tính $f(t)+g(t)$ có trọng số hằng
B. Phép tích chập $f(t)*g(t)$ giữa hai tín hiệu nhân quả
C. Phép lấy đạo hàm thương số $\frac{d}{dt}[f(t)/g(t)]$
D. Phép nhân điểm trực tiếp từng thời điểm $f(t)\cdot g(t)$

**Câu 106.** Vì sao ngõ ra số của vi điều khiển (MCU) không được nối trực tiếp để cấp điện cho các cơ cấu chấp hành như động cơ DC hay cuộn hút solenoid?

A. Tải cảm chỉ hoạt động đúng khi điện trở nối tiếp đầu vào đúng bằng $250\,\Omega$ để tạo mức áp $1\text{–}5\text{ V}$
B. Chân MCU bị giới hạn công suất rất nhỏ (cỡ vài chục mW) so với tải hàng chục W nên bắt buộc qua mạch lái và nguồn ngoài
C. Ngõ ra MCU không thể phát được tín hiệu điều chế độ rộng xung PWM ở tần số trên $20\text{ kHz}$ cho tải cảm
D. Chân MCU chỉ tạo được tín hiệu xoay chiều ba pha nên không tương thích trực tiếp với tải một chiều

**Câu 107.** Với hệ bậc hai thiếu tắt dần ($0 < \zeta < 1$), nhận định nào đúng về sự phụ thuộc của các chỉ tiêu $POT$, $t_p$ và $t_s$ vào hai thông số $\zeta$ và $\omega_n$?

A. Cả ba chỉ tiêu $POT$, $t_p$ và $t_s$ đều hoàn toàn độc lập với $\omega_n$ và chỉ thay đổi khi giá trị khuếch đại $K$ biến thiên
B. Tiêu chuẩn xác lập $\pm 2\%$ cho $t_s \approx 3/(\zeta\omega_n)$ ngắn hơn so với tiêu chuẩn xác lập $\pm 5\%$ cho $t_s \approx 4/(\zeta\omega_n)$
C. Độ vọt lố $POT$ chỉ phụ thuộc duy nhất vào $\zeta$; còn thời gian đạt đỉnh $t_p$ và thời gian xác lập $t_s$ tỷ lệ nghịch với $\omega_n$
D. Thời gian đạt đỉnh $t_p$ chỉ phụ thuộc duy nhất vào $\zeta$; còn độ vọt lố $POT$ và thời gian xác lập $t_s$ tỷ lệ thuận với $\omega_n$

**Câu 108.** Trong triển khai bộ điều khiển PID thực tế khi cơ cấu chấp hành bị bão hòa, cặp kỹ thuật nào sau đây được dùng trực tiếp để chống bão hòa tích phân (integral windup)?

A. Lấy đạo hàm tín hiệu đo và mở rộng dải công suất tuyến tính vô hạn
B. Chuyển sang điều khiển vòng hở và ngắt hoàn toàn phản hồi vị trí đầu ra
C. Tăng mạnh hệ số $K_i$ và đặt trước bộ lọc thông cao cho tín hiệu sai lệch
D. Kẹp tích phân (clamping) và kỹ thuật tính ngược (back-calculation)

**Câu 109.** Encoder quay dùng hai kênh A, B lệch pha $90^\circ$ và kênh Z. Phát biểu nào dưới đây về encoder tương đối và encoder tuyệt đối là ĐÚNG?

A. Kênh A, B lệch pha quyết định chiều quay, kênh Z cho 1 xung/vòng làm mốc; encoder tuyệt đối biết ngay vị trí khi bật nguồn, không cần về gốc
B. Encoder tương đối xác định được chiều quay và vị trí tuyệt đối ngay khi chỉ quan sát một kênh A duy nhất vì kênh này có sẵn bit dấu và đường mã tuyệt đối
C. Encoder tuyệt đối vẫn phải thực hiện về gốc mỗi lần bật nguồn vì mã đĩa của nó chỉ là mã tương đối mở rộng
D. Giao diện SSI cần nhiều dây hơn kiểu song song nên bất tiện hơn khi truyền đi xa tới bộ điều khiển trung tâm

**Câu 110.** Khi xấp xỉ bậc thấp cho một hệ thống tuyến tính ổn định, nhận định nào phản ánh đúng bản chất của cực trội (dominant pole) và hiện tượng triệt tiêu cực–không (pole-zero cancellation)?

A. Cực trội luôn nằm trên trục ảo $j\omega$ để duy trì dao động, và việc triệt tiêu cực–không chỉ áp dụng được khi hệ thống tồn tại cực nằm bên phải trục ảo.
B. Cực trội nằm xa trục ảo $j\omega$ nhất do suy giảm nhanh nhất, và một cặp cực–không nằm sát nhau ở nửa trái luôn khuếch đại biên độ đáp ứng quá độ.
C. Cực trội nằm gần trục ảo $j\omega$ nhất do suy giảm chậm nhất, và một cặp cực–không nằm sát nhau ở nửa trái có thể triệt tiêu gần đúng để giảm bậc mô hình.
D. Cực trội được xác định bởi điểm không có độ lớn lớn nhất, và phép triệt tiêu cực–không làm thay đổi hoàn toàn phương trình đặc trưng sang bậc cao hơn.

**Câu 111.** Vì sao bộ điều khiển thường cần một mạch giao tiếp công suất nằm giữa nó và cơ cấu chấp hành?

A. Vì tín hiệu lệnh từ bộ điều khiển quá yếu, không kéo trực tiếp được tải
B. Vì cơ cấu chấp hành luôn đòi hỏi tín hiệu số được cách ly hoàn toàn
C. Vì mạch giao tiếp công suất giúp tăng tốc độ lấy mẫu của hệ thống
D. Vì bản thân bộ điều khiển không thể tạo ra bất kỳ dạng lệnh điều khiển nào

**Câu 112.** Khi đo nhiệt độ bằng cảm biến Pt100 đặt xa bộ điều khiển, vì sao cấu hình 4 dây (Kelvin) loại bỏ được sai số điện trở dây dẫn triệt để hơn cấu hình 2 dây?

A. Cấu hình 4 dây biến cảm biến Pt100 từ loại thụ động sang chủ động nên không còn phụ thuộc vào nguồn dòng kích thích ngoài
B. Bốn dây dẫn được mắc song song giúp chia tư điện trở đường dây và đồng thời tự bù phi tuyến hàm mũ như nhiệt điện trở NTC
C. Hai dây trong tự sinh sức điện động nhiệt điện bù ngược với sụt áp trên hai dây ngoài theo hiệu ứng giống cặp nhiệt điện
D. Hai dây ngoài dẫn dòng kích thích, hai dây trong đo áp với trở kháng vào cao nên hầu như không sụt áp dây đo

**Câu 113.** Nhận định nào mô tả đúng sự khác biệt vận hành giữa động cơ bước (stepper motor) và động cơ không chổi than (BLDC)?

A. Động cơ bước luôn yêu cầu chuyển mạch điện tử theo cảm biến vị trí rotor, còn BLDC chạy vòng hở nhờ đếm trực tiếp số xung cấp vào
B. Cả động cơ bước và BLDC đều phải duy trì tốc độ đồng bộ cứng với tần số lưới $50\text{ Hz}$ mà không thể điều chỉnh bằng mạch lái
C. Stepper quay rời rạc ($\theta = N_p\theta_s$), dễ mất bước khi quá tải; BLDC chuyển mạch điện tử ít mòn, hiệu suất cao
D. Động cơ BLDC dùng cổ góp chổi than cơ khí để tự đảo chiều dòng điện, còn động cơ bước điều tốc hoàn toàn bằng điện áp một chiều

**Câu 114.** Hệ thống nào sau đây là ví dụ điển hình của bài toán điều khiển bám quỹ đạo (Servo control / Tracking)?

A. Hệ thống cân bằng con lắc ngược giữ góc lệch luôn bằng không độ quanh vị trí thẳng đứng
B. Hệ thống ổn định góc tư thế drone luôn giữ sai số góc nghiêng bằng không tại vị trí đứng yên
C. Hệ thống treo chủ động giữ độ rung động thân xe luôn xấp xỉ bằng không trên mặt đường
D. Hệ thống cánh tay robot công nghiệp di chuyển khớp bám theo quỹ đạo thay đổi theo thời gian

**Câu 115.** Khi hệ thống chịu tác động của tín hiệu đặt dạng bậc thang đơn vị (step input), nhận định nào đúng về sai số xác lập $e_{ss}$ giữa đối tượng Type-0 và Type-1 dưới bộ điều khiển PD và PI/PID?

A. Cả đối tượng Type-0 và Type-1 đều không thể triệt tiêu sai số xác lập trước tín hiệu bậc thang ngay cả khi đã bổ sung khâu tích phân của PI hoặc PID.
B. Đối tượng Type-0 dùng bộ PD luôn triệt tiêu hoàn toàn $e_{ss} = 0$, còn đối tượng Type-1 buộc phải có thêm khâu tích phân I mới đạt được $e_{ss} = 0$.
C. Đối tượng Type-0 dùng bộ PD vẫn còn sai số xác lập khác không và cần PI/PID để đạt $e_{ss} = 0$, còn đối tượng Type-1 tự đạt $e_{ss} = 0$ ngay với P/PD.
D. Cả đối tượng Type-0 và Type-1 đều đạt $e_{ss} = 0$ chỉ với bộ điều khiển PD miễn là chọn độ lợi đạo hàm $K_d$ đủ lớn để làm nhanh đáp ứng.

**Câu 116.** Theo quy trình chỉnh định thủ công (manual tuning) cho bộ điều khiển PID, thứ tự thao tác chuẩn nào sau đây nên được thực hiện?

A. Đặt $K_p=K_i=0$, tăng $K_d$ trước, tiếp theo tăng $K_i$, cuối cùng tăng $K_p$ rồi lặp lại
B. Đặt $K_i=K_d=0$, tăng $K_p$ trước, tiếp theo tăng $K_i$, cuối cùng tăng $K_d$ rồi lặp lại
C. Đặt $K_p=K_d=0$, tăng $K_i$ trước, tiếp theo tăng $K_p$, cuối cùng tăng $K_d$ rồi lặp lại
D. Đặt $K_i=K_d=0$, tăng $K_p$ trước, tiếp theo tăng $K_d$, cuối cùng tăng $K_i$ rồi lặp lại

**Câu 117.** Biểu diễn giá trị phức $G(j\omega)=\operatorname{Re}+j\operatorname{Im}$ dưới dạng vector trên mặt phẳng phức, phát biểu nào dưới đây là ĐÚNG?

A. Độ dài vector cho độ lệch pha, còn góc so với trục thực dương cho biên độ của đáp ứng tần số
B. Độ dài là biên độ $M(\omega)$, góc so với trục thực dương là pha; đổi $\omega$ thì đầu mút vạch quỹ đạo
C. Độ dài vector đổi theo $\omega$ nhưng góc của nó luôn đứng yên, không phụ thuộc vào tần số kích thích
D. Vector này chỉ dùng khi $\omega=1\text{ rad/s}$, còn với các tần số khác phải dùng giản đồ Bode riêng để bù đắp phần còn thiếu

**Câu 118.** Trong nhóm cảm biến rời rạc thường gặp ở trạm điều khiển tuần tự, cảm biến tiệm cận cảm ứng (inductive proximity sensor) phù hợp nhất cho nhiệm vụ nào?

A. Nhận diện màu sắc bề mặt của thùng giấy từ khoảng cách rất xa bằng tia sáng
B. Phát hiện vật thể bằng kim loại mà không cần tiếp xúc cơ khí trực tiếp
C. Xác nhận hành trình cuối cùng thông qua cần gạt tiếp điểm chịu va đập mạnh
D. Đo chính xác mực chất lỏng trong bồn bằng phao cơ khí nổi trên mặt thoáng

**Câu 119.** Trong mạch Schmitt trigger đảo dùng op-amp, cách đấu tín hiệu và hồi tiếp tạo ra hai ngưỡng phụ thuộc trạng thái như thế nào?

A. $V_{\text{in}}$ vào ngõ đảo $-$, tham chiếu cộng hồi tiếp dương từ $V_{\text{out}}$ về ngõ $+$, tạo 2 ngưỡng $V_H, V_L$ phụ thuộc mức ngõ ra
B. Tín hiệu cảm biến đưa vào ngõ không đảo còn hồi tiếp dương đưa về ngõ đảo, tạo ngưỡng độc lập với ngõ ra nên mạch hành xử như bộ so sánh đơn ngưỡng thông thường
C. Ngưỡng cao và thấp được cố định bởi hai điện trở chia áp độc lập, không phụ thuộc mức hiện tại của ngõ ra
D. Op-amp hoạt động không hồi tiếp nên hai ngưỡng hình thành tự động do độ trễ nội của chính op-amp

**Câu 120.** Một hệ thống điều khiển được gọi là ổn định theo tiêu chuẩn BIBO (Bounded-Input Bounded-Output) khi thỏa mãn tính chất nào sau đây?

A. Tín hiệu sai số xác lập của hệ thống bắt buộc phải triệt tiêu hoàn toàn về không đối với mọi dạng tín hiệu tham chiếu có biên độ hữu hạn.
B. Mọi tín hiệu đầu vào đều phải giảm dần về không theo thời gian thì đáp ứng đầu ra của hệ thống mới được đảm bảo hội tụ về một hằng số hữu hạn.
C. Chỉ cần đáp ứng của hệ thống đối với tín hiệu bậc thang đơn vị đạt giá trị hữu hạn thì hệ thống chắc chắn ổn định với mọi kích thích hình sin.
D. Mọi tín hiệu đầu vào bị chặn bởi một hằng số hữu hạn $|r(t)| \le M$ đều tạo ra tín hiệu đầu ra cũng bị chặn bởi một hằng số hữu hạn $|y(t)| \le N$.

**Câu 121.** Cặp biến đổi nào sau đây ghép đúng tính chất dịch thời gian (trễ) và tính chất dịch tần số (tắt dần mũ) trong miền Laplace?

A. $\mathcal{L}\{f(t-a)u(t-a)\} = e^{as}F(s)$ và $\mathcal{L}\{e^{-at}f(t)\} = F(s-a)$
B. $\mathcal{L}\{f(t-a)u(t-a)\} = e^{-as}F(s)$ và $\mathcal{L}\{e^{-at}f(t)\} = F(s+a)$
C. $\mathcal{L}\{f(t-a)u(t-a)\} = F(s+a)$ và $\mathcal{L}\{e^{-at}f(t)\} = e^{-as}F(s)$
D. $\mathcal{L}\{f(t-a)u(t-a)\} = aF(s)$ và $\mathcal{L}\{e^{-at}f(t)\} = F(s)/a$

**Câu 122.** Xét hệ bậc một $\dot{y}=(Ku-y)/\tau$ với $K,\tau>0$. Khi ngõ ra $y$ đang lớn hơn $Ku$ thì hành vi của ngõ ra là gì?

A. Ngõ ra giảm dần và tiến về giá trị cân bằng xác lập
B. Ngõ ra tăng dần với tốc độ không đổi cho tới khi bão hòa
C. Ngõ ra dao động quanh giá trị xác lập với biên độ không đổi
D. Ngõ ra giữ nguyên giá trị vì hệ đã ở trạng thái cân bằng

**Câu 123.** Khi điều kiện đầu khác không, biến đổi Laplace của đạo hàm bậc hai $\mathcal{L}\{f''\}$ là gì?

A. $s^2F(s)-sf'(0)-f(0)$
B. $s^2F(s)-f'(0)$
C. $s^2F(s)-sf(0)-f'(0)$
D. $s^2F(s)$ với điều kiện đầu bằng không

**Câu 124.** Xét một cặp cực phức liên hợp ổn định $p = -\sigma \pm j\omega_d$ (với $\sigma > 0$, $\omega_d > 0$) trên mặt phẳng phức $s$. Khi dịch chuyển vị trí cặp cực này, nhận định nào mô tả đúng tác động lên hằng số thời gian $\tau = 1/|\operatorname{Re}(p)|$ và đáp ứng quá độ?

A. Tăng độ lớn $|\operatorname{Re}(p)|$ làm tăng $\tau$ nên đáp ứng xác lập chậm hơn, còn tăng $|\operatorname{Im}(p)|$ làm tăng thời gian quá độ $t_s$ theo quy tắc $4\tau$.
B. Tăng độ lớn $|\operatorname{Re}(p)|$ làm giảm $\tau$ nên đáp ứng tắt nhanh hơn, còn tăng $|\operatorname{Im}(p)|$ làm tăng tần số dao động $\omega_d$ của đáp ứng.
C. Tăng độ lớn $|\operatorname{Re}(p)|$ không ảnh hưởng đến thời gian quá độ $t_s$, còn tăng $|\operatorname{Im}(p)|$ làm giảm độ vọt lố do cực tiến gần trục thực âm.
D. Tăng độ lớn $|\operatorname{Re}(p)|$ làm giảm $\tau$ nên đáp ứng dao động nhanh hơn, còn tăng $|\operatorname{Im}(p)|$ làm giảm tốc độ tắt dần của biên độ bao ngoài.

**Câu 125.** Trong dạng gia số của PID số, đạo hàm bậc hai của sai số thường được xấp xỉ bằng sai phân bậc hai. Cách viết nào đúng cả công thức và số mẫu sai lệch cần lưu trữ?

A. $\dfrac{e(k)-e(k-1)}{T}$ — chỉ cần lưu 2 mẫu sai lệch gần nhất
B. $\dfrac{e(k)-2e(k-1)+e(k-2)}{T^2}$ — cần lưu 3 mẫu sai lệch gần nhất
C. $\dfrac{e(k)-2e(k-1)+e(k-2)}{T}$ — cần lưu 4 mẫu sai lệch gần nhất của hệ
D. $\dfrac{e(k)+2e(k-1)+e(k-2)}{T^2}$ — cần lưu 5 mẫu sai lệch gần nhất

**Câu 126.** Trong thiết kế an toàn cho hệ điều khiển tuần tự dùng rơ-le/PLC, phát biểu nào sau đây đúng nhất về khóa chéo (interlocking) và nút dừng khẩn cấp (E-stop)?

A. Khóa chéo nối tiếp tiếp điểm NC chặn hai cuộn đối nghịch, còn E-stop chỉ là tín hiệu điều khiển nên vẫn cần ngắt nguồn vật lý
B. Nút E-stop đã tự cắt nguồn động lực chính nên không cần thiết bị cách ly nguồn vật lý hay khóa chéo rơ-le
C. Khóa chéo bằng mã lệnh đủ an toàn tuyệt đối cho mọi tải nặng, nên tiếp điểm thường đóng NC vật lý là dư thừa
D. Nút E-stop chỉ dùng để tạm dừng đếm định thời, còn khóa chéo tiếp điểm NO dùng để bật đồng thời hai cuộn dây ngược chiều

**Câu 127.** Khi phân tích hệ thống điều khiển theo dòng thông tin (Information flow) và dòng năng lượng (Energy flow), nhận định nào là chính xác?

A. Tín hiệu `4–20 mA`, `0–10 V` và giao thức `RS485/Modbus/CAN` thuộc dòng năng lượng chính
B. Dòng năng lượng truyền trực tiếp từ cảm biến đo lường ngược về bộ điều khiển qua tín hiệu `PWM`
C. Dòng thông tin mang tín hiệu yếu; dòng năng lượng từ nguồn qua mạch công suất tới chấp hành
D. Mọi lệnh truyền thông số như `UART` hay `one-wire` đều cung cấp đủ công suất kéo trực tiếp động cơ

**Câu 128.** Khi thiết lập cấu hình mô phỏng trong Simulink, nhận định nào phân biệt đúng vai trò giữa nhóm thời gian mô phỏng và nhóm cấu hình bộ giải (Solver)?

A. `Solver Type` chỉ dùng khi xuất đồ thị sang Workspace; `Step Size` tự động thay thế hoàn toàn `Stop Time`
B. `Start Time` và `Stop Time` quyết định thuật toán tích phân số; `Solver Type` chỉ đặt đơn vị trục thời gian
C. `Start Time` đặt giới hạn trên của bước tính toán; `Max Step Size` quy định tổng số giây chạy mô phỏng
D. `Start Time` và `Stop Time` giới hạn khoảng thời gian chạy; `Solver Type` chọn chế độ bước cố định hoặc biến thiên

**Câu 129.** Phát biểu nào dưới đây về nguyên lý và đặc tính của cuộn hút solenoid là ĐÚNG?

A. Dòng điện qua cuộn dây sinh lực điện từ hút lõi sắt từ theo chiều tịnh tiến hai vị trí; lò xo kéo hồi vị khi ngắt điện, dùng cho van điện từ và chốt khóa
B. Solenoid biến đổi điện năng thành chuyển động quay liên tục qua cơ cấu khuếch đại cơ khí nên điều khiển được van tỉ lệ một cách liên tục
C. Lực hút của solenoid là hằng số theo thiết kế, hoàn toàn không phụ thuộc vào độ lớn dòng điện, khe hở từ hay tiết diện lõi sắt từ
D. Cuộn dây solenoid chỉ được thiết kế để làm việc hoàn toàn với nguồn điện một chiều áp cao nên khi đấu vào nguồn xoay chiều thì cuộn dây sẽ lập tức quá nhiệt và cháy

**Câu 130.** Xét cấu trúc hàm truyền bộ điều khiển PI là $G_c(s) = K_p + K_i/s$ so với PD là $G_c(s) = K_p + K_d s$ trong vòng hồi tiếp âm đơn vị. Điểm khác biệt đặc trưng nhất về cực và bậc phương trình đặc trưng là gì?

A. Bộ điều khiển PD thêm một cực tại gốc tọa độ nên làm tăng bậc phương trình đặc trưng vòng kín lên một đơn vị.
B. Bộ điều khiển PI thêm một cực tại gốc tọa độ và một điểm không, làm tăng bậc phương trình đặc trưng vòng kín thêm một.
C. Bộ điều khiển PI loại bỏ bớt một cực của đối tượng ban đầu nên luôn giữ bậc phương trình đặc trưng vòng kín giảm đi một.
D. Cả bộ điều khiển PI và PD đều không thêm cực mới mà chỉ bổ sung hai điểm không thực dương để kéo quỹ đạo sang trái.

**Câu 131.** Phát biểu nào dưới đây về chuỗi đo lường từ cảm biến tới bộ điều khiển và sự phân biệt transducer với smart sensor là ĐÚNG?

A. Điều hòa tín hiệu là khâu duy nhất quyết định tổng sai số đo của hệ nên các khâu còn lại có thể bỏ qua hoàn toàn mà hệ vẫn giữ độ chính xác tương đương
B. Transducer và smart sensor là hai tên gọi khác nhau của cùng một loại thiết bị nên không có điểm gì cần phân biệt
C. Mỗi khâu của chuỗi đều đóng góp sai số vào tổng sai số; smart sensor tích hợp cảm biến, điều hòa, ADC và giao tiếp số trong một gói duy nhất
D. ADC không ảnh hưởng tới độ phân giải tổng của hệ vì bộ điều khiển luôn có thể nội suy thêm các mức trung gian

**Câu 132.** Xét cặp cực phức $s=-\sigma\pm j\omega_d$ của hệ bậc hai trên mặt phẳng $s$. Phát biểu nào dưới đây về ý nghĩa hình học của chúng là ĐÚNG?

A. Khoảng cách từ gốc tọa độ đến cực bằng $\omega_n$, và $\cos\theta=\omega_d/\omega_n$ với $\theta$ là góc với trục thực âm
B. Khoảng cách từ gốc tọa độ đến cực bằng $\omega_d$, và $\sin\theta=\sigma/\omega_n$ với $\theta$ là góc với trục thực âm
C. Khoảng cách từ gốc đến cực bằng $\omega_n$, và $\cos\theta=\sigma/\omega_n=\zeta$ với $\theta$ là góc với trục thực âm
D. Khoảng cách từ gốc tọa độ đến cực bằng $\omega_n$, và $\sin\theta=\sigma/\omega_n$ với $\theta$ là góc với trục thực âm

**Câu 133.** Trong bài toán điều tốc xe đi lên dốc, vị trí bàn đạp ga mà người lái thực hiện tương ứng với thuật ngữ cốt lõi nào sau đây?

A. Biến thao tác — đại lượng điều chỉnh qua cơ cấu chấp hành
B. Tín hiệu tham chiếu — giá trị đặt trước cần duy trì của hệ thống điều khiển
C. Nhiễu — tác động ngoại lai phá hỏng giá trị mong muốn
D. Biến điều khiển — đại lượng cần giữ theo mong muốn

**Câu 134.** So với hệ ban đầu, việc bổ sung một khâu động học gần vùng cắt biên $\omega_{gc}$ tác động thế nào lên dự trữ ổn định của hệ?

A. Thêm điểm không thực luôn làm giảm dự trữ ổn định vì nó tạo trễ pha bổ sung tại vùng cắt biên
B. Việc bổ sung cực hay điểm không không làm thay đổi dự trữ ổn định mà chỉ thay đổi biên độ cao tần, nên việc chọn cực bù là bài toán không ràng buộc
C. Thêm cực thực luôn làm tăng dự trữ ổn định vì nó kéo đường biên độ dốc xuống sâu hơn ở cao tần
D. Thêm cực thực tạo trễ pha tối đa $-90^\circ$ làm giảm PM và GM; thêm điểm không LHP tạo sớm pha tối đa $+90^\circ$ giúp tăng PM

**Câu 135.** Hiện tượng rung đóng cắt liên tục (chattering) ở bộ điều khiển On-Off dùng một ngưỡng duy nhất xảy ra trực tiếp do nguyên nhân nào?

A. Tín hiệu đặt $r$ được giữ cố định quá lâu làm bộ đếm chu kỳ tự động đảo trạng thái công tắc theo quy luật hình sin
B. Độ rộng dải trễ $W = 2\delta$ được thiết kế quá lớn làm cơ cấu chấp hành bị kẹt cứng tại biên trên $y_H$ trong nhiều giờ
C. Nhiễu đo nhỏ làm tín hiệu cắt qua lại ngưỡng đơn liên tục khiến relay đóng cắt dày đặc, giảm tuổi thọ
D. Điện trở cuộn hút relay giảm xuống bằng không làm dòng điện nuôi vượt định mức chịu tải của tầng công suất

**Câu 136.** Về các chỉ tiêu thời gian của đáp ứng thời gian, phát biểu nào dưới đây ĐÚNG?

A. Thời gian tăng được đo từ khi có ngõ vào cho tới lúc đáp ứng vào dải dung sai
B. Thời gian đỉnh $t_p$ chỉ được định nghĩa cho hệ có dao động $0<\zeta<1$
C. Thời gian tăng $t_r$ luôn bằng $1.8/\omega_n$ với mọi hệ bậc hai
D. Thời gian đỉnh xuất hiện với mọi hệ kể cả hệ không dao động

**Câu 137.** Phát biểu nào dưới đây về quy trình và giới hạn của phương pháp Ziegler–Nichols là ĐÚNG?

A. Phương pháp áp dụng chắc chắn được cho mọi hệ rất phi tuyến hoặc vốn bất ổn
B. Kẻ tiếp tuyến xuất phát từ gốc tọa độ đến điểm dốc nhất của đường chữ S để xác định $L$ và $R$
C. Cả phương pháp vòng hở lẫn vòng kín đều ghi nhận cực đại $K_u$ và chu kỳ dao động
D. Phương pháp vòng kín: đặt $K_i=K_d=0$, tăng $K_p$ đến khi dao động duy trì rồi ghi $K_u, P_u$

**Câu 138.** Trong sơ đồ SFC, quy ước đồ họa và ý nghĩa hoạt động giữa phân nhánh/hội tụ OR và phân nhánh/hội tụ AND khác nhau ở điểm nào?

A. Nhánh OR dùng một đường ngang đơn để chọn một lối rẽ, còn nhánh AND dùng hai đường ngang song song để chạy đồng thời
B. Nhánh OR bắt buộc quay lại bước khởi tạo sau khi chọn nhánh, còn nhánh AND cấm toàn bộ cơ cấu chấp hành hoạt động
C. Cả nhánh OR lẫn nhánh AND đều dùng một đường ngang đơn, chỉ khác nhau ở màu sắc của các hình chữ nhật bước
D. Nhánh OR dùng hai đường ngang song song để chạy đồng thời, còn nhánh AND dùng một đường ngang đơn để chọn lọc

**Câu 139.** Khi sử dụng biến đổi Laplace để giải phương trình vi phân tuyến tính mô tả hệ điều khiển, giả thiết mọi điều kiện đầu bằng không giúp đơn giản hóa $\mathcal{L}\{d^n y/dt^n\}$ thành biểu thức nào?

A. $n s Y(s)$
B. $s^{n-1}Y(s)$
C. $s^n Y(s)$
D. $Y(s)/s^n$

**Câu 140.** Phát biểu nào dưới đây về vai trò của MATLAB/Simulink trong học tập và nghiên cứu điều khiển là ĐÚNG?

A. Workspace là nơi soạn thảo và lưu trữ mã nguồn của các chương trình MATLAB
B. Lệnh gõ trực tiếp chỉ thực thi được trong Script chứ không chạy được ở Command Window
C. MATLAB và Simulink có thể thay thế hoàn toàn việc hiểu bản chất lý thuyết điều khiển của hệ thống trong mọi tình huống
D. Công cụ mô phỏng hỗ trợ phân tích, đánh giá hệ thống nhưng không thay thế được kiến thức lý thuyết

**Câu 141.** Trong phân tích hàm truyền $G(s) = N(s)/D(s)$ của hệ tuyến tính bất biến, phát biểu nào mô tả đúng vai trò của các cực (poles) và các điểm không (zeros)?

A. Cả cực và điểm không đều cùng quyết định trực tiếp tính ổn định của hệ thống thông qua nghiệm của phương trình đặc trưng $N(s)D(s) = 0$.
B. Các điểm không quyết định tính ổn định và tốc độ đáp ứng, còn các cực chỉ làm biến đổi hình dạng đáp ứng quá độ mà không làm đổi tính ổn định.
C. Các cực chỉ ảnh hưởng đến độ lợi xác lập của hệ thống, còn các điểm không hoàn toàn chi phối chu kỳ dao động tắt dần của đáp ứng tự do.
D. Các cực quyết định tính ổn định và tốc độ đáp ứng, còn các điểm không làm biến đổi hình dạng đáp ứng quá độ nhưng không làm đổi tính ổn định.

**Câu 142.** Phát biểu nào dưới đây phân biệt ĐÚNG giữa động học (kinematics) và động lực học (dynamics) của một hệ cơ?

A. Cả hai phân ngành đều bắt buộc phải xét đến lực ma sát khi mô tả chuyển động
B. Động lực học chỉ mô tả vị trí và vận tốc, không liên quan tới trạng thái hệ
C. Động học xét lực và mô-men gây ra chuyển động, còn động lực học chỉ mô tả hình học chuyển động của hệ
D. Động học mô tả hình học chuyển động không xét lực; động lực học liên hệ lực và chuyển động

**Câu 143.** Khi lập bảng Routh, nếu xuất hiện một số $0$ ở cột đầu tiên nhưng các giá trị còn lại trên cùng hàng đó không đồng thời bằng $0$, cách xử lý chuẩn xác là gì?

A. Lập đa thức phụ $A(s)$ từ hàng ngay phía trên, lấy đạo hàm $dA/ds$ để thay toàn bộ hàng chứa số $0$, rồi tiếp tục tính bảng như bình thường.
B. Xóa bỏ trực tiếp hàng chứa số $0$, hạ bậc phương trình đặc trưng đi một đơn vị và kết luận hệ thống có đúng một cực nằm tại gốc tọa độ.
C. Thay số $0$ bằng $\varepsilon > 0$ rất nhỏ, lập tiếp bảng Routh theo $\varepsilon$ và xét $\varepsilon \to 0^+$ để đếm đổi dấu.
D. Đổi dấu tất cả các hệ số ở hàng ngay bên dưới số $0$, giữ nguyên số $0$ đó khi chia và kết luận ngay rằng hệ thống đang ở trạng thái ổn định biên.

**Câu 144.** Trong cấu trúc bốn khối cơ bản của hệ thống điều khiển hồi tiếp, khối nào trực tiếp chuyển đổi lệnh điều khiển thành tác động cơ khí, nhiệt hoặc điện từ lên đối tượng?

A. Cơ cấu chấp hành (Actuator), tiếp nhận lệnh điều khiển và sinh lực hoặc năng lượng tác động
B. Bộ điều khiển (Controller), chuyên thực thi thuật toán so sánh và tính toán sai số điều khiển
C. Đối tượng điều khiển (Plant), nơi trực tiếp diễn ra quá trình vật lý cần được giám sát và ổn định
D. Cảm biến (Sensor), chuyên đo lường biến quá trình và chuyển thành tín hiệu điện phản hồi

**Câu 145.** Phát biểu nào dưới đây về kiến trúc DAC trên vi điều khiển và vòng điều khiển thời gian thực trong ngắt định thời là ĐÚNG?

A. Vòng điều khiển trong ngắt định thời không có ràng buộc nào về thời gian thực thi vì bộ định thời luôn tạm dừng CPU cho tới khi xong chu kỳ điều khiển mới
B. Filter RC sau ngõ ra PWM nên chọn hằng số thời gian RC thật nhỏ để gợn áp $\Delta V$ giảm tối đa và đáp ứng nhanh tức thì
C. R-2R chỉ cần hai giá trị $R,2R$; PWM+RC cần $f_c\ll f_{PWM}$, RC lớn giảm gợn nhưng $t_s\approx 4RC$ chậm; ngắt phải thỏa $t_{exec}\ll T$
D. Mạng bậc thang R-2R bắt buộc cần $2^N$ giá trị điện trở khác nhau nên không khả thi khi số bit của DAC tăng lên

**Câu 146.** Khi nhiều chỉ tiêu thiết kế miền thời gian cùng ràng buộc lên vị trí cực, cách xử lý nào dưới đây là ĐÚNG?

A. Chỉ cần thỏa mãn chỉ tiêu $POT$, vì $t_r$ và $t_s$ sẽ tự động đạt theo tỷ lệ hình học
B. Đặt cực sát biên của từng miền để tận dụng tối đa băng thông khả dụng của hệ thống
C. Chọn miền ràng buộc rộng nhất để dễ thỏa mãn, rồi tinh chỉnh cực sau khi mô phỏng
D. Lấy phần giao các miền, tuân thủ điều kiện chặt hơn và đặt cực lùi sâu vào trong có dự phòng

**Câu 147.** Khi sử dụng lệnh MATLAB `[Gm, Pm, Wcg, Wcp] = margin(sys)` để đọc các dự trữ ổn định của hệ vòng hở `sys`, lưu ý kỹ thuật nào sau đây giúp tránh đọc sai kết quả?

A. Biến `Gm` luôn mang giá trị âm khi hệ ổn định (nên phải lấy trị tuyệt đối), còn `Pm` được trả về ở đơn vị radian thay vì độ nên phải nhân $180/\pi$.
B. Biến `Wcg` và `Wcp` đều được trả về ở đơn vị Hz thay vì rad/s, còn `Gm` chỉ chính xác đối với hệ bậc nhất không tồn tại tần số cắt pha hữu hạn.
C. `Gm` ở thang tuyến tính (cần `20*log10(Gm)` để đổi dB), `Wcg` ứng với tần số cắt pha $\omega_{pc}$, `Wcp` ứng với tần số cắt biên $\omega_{gc}$.
D. Biến `Gm` được trả về trực tiếp ở đơn vị dB (không cần đổi logarit), còn `Wcg` ứng với tần số cắt biên $\omega_{gc}$ và `Wcp` ứng với tần số cắt pha $\omega_{pc}$.

**Câu 148.** So sánh kiến trúc ADC xấp xỉ liên tiếp (SAR) và ADC Sigma-Delta trong hệ thống đo lường điều khiển, đặc trưng đánh đổi nào sau đây đúng?

A. SAR chuyển đổi nhanh ($10\text{–}16$ bit) hợp vòng lặp nhanh; Sigma-Delta chậm hơn nhưng đạt độ phân giải cao ($16\text{–}24$ bit)
B. Kiến trúc Sigma-Delta tính bước lượng tử theo $V_{\text{ref}}/(2^N - 1)$, còn kiến trúc SAR luôn dùng cố định mức $V_{\text{ref}}/2^{N-1}$
C. Kiến trúc SAR đạt độ phân giải cao nhất ($16\text{–}24$ bit) nhưng tốc độ lấy mẫu chậm hơn nhiều so với kiến trúc Sigma-Delta
D. Cả hai kiến trúc đều bắt buộc giữ tốc độ chuyển đổi giống nhau và chỉ khác nhau về loại tín hiệu tương tự ngõ vào $4\text{–}20\text{ mA}$ hay áp

**Câu 149.** Hệ khối – lò xo – giảm chấn $m\ddot{x}+c\dot{x}+kx=F(t)$ chuẩn hóa về dạng chuẩn với $\omega_n=\sqrt{k/m}$ và $\zeta=\frac{c}{2\sqrt{mk}}$. Ý nghĩa vật lý của hai tham số này là gì?

A. Cả hai tham số này chỉ ảnh hưởng tới biên độ và độ lệch của giá trị xác lập
B. $\omega_n$ cho biết tốc độ đáp ứng tự nhiên, $\zeta$ cho biết mức dập tắt dao động
C. $\omega_n$ cho biết mức dập tắt dao động, $\zeta$ cho biết tốc độ đáp ứng tự nhiên
D. Cả hai tham số đều quyết định biên độ của giá trị xác lập hệ

**Câu 150.** Ưu điểm chính và hạn chế cố hữu của bộ điều khiển đóng ngắt (On-Off controller) với ngõ ra $u \in \{0, 1\}$ là gì?

A. Giữ cố định trạng thái đóng liên tục khi đạt giá trị đặt để tránh dao động nhưng tiêu thụ công suất gấp đôi so với điều khiển tuyến tính
B. Cấu trúc đơn giản, chi phí thấp và không cần dò tham số nhưng đầu ra luôn dao động quanh giá trị đặt và dễ mòn tiếp điểm cơ khí
C. Triệt tiêu hoàn toàn sai số xác lập và độ vọt lố trên mọi đối tượng nhiệt nhưng đòi hỏi thuật toán ước lượng mô hình rất phức tạp
D. Chỉ hoạt động ổn định với cơ cấu chấp hành thủy lực áp suất cao và hoàn toàn không thể ứng dụng cho lò nhiệt hay rơ-le điện từ

---

## PHẦN IV: CÂU HỎI LÝ THUYẾT (CÂU 151 – CÂU 200)

**Câu 151.** Trong mạch cầu H gồm bốn khóa công suất `Q1`, `Q2`, `Q3`, `Q4` (nhánh trái: `Q1` trên – `Q2` dưới; nhánh phải: `Q3` trên – `Q4` dưới; `Q1+Q4` quay thuận, `Q2+Q3` quay nghịch), nhận định nào mô tả đúng các trạng thái hãm, trôi tự do và cấm?

A. Đóng `Q2+Q4` để hãm (brake), ngắt cả bốn khóa để trôi tự do (coast), còn đóng `Q1+Q2` hay `Q3+Q4` gây ngắn mạch nguồn bị cấm
B. Đóng đồng thời `Q1+Q3` vừa hãm động năng vừa đảo chiều dòng tức thời mà không gây sụt áp trên nguồn cấp ngoài cho mạch
C. Đóng đồng thời `Q1+Q2` tạo hãm động năng an toàn, còn ngắt cả bốn khóa sẽ gây ngắn mạch nguồn cấp (shoot-through) nguy hiểm
D. Đóng đồng thời `Q2+Q4` cho động cơ trôi tự do (coast), còn đóng cặp `Q1+Q2` hoặc `Q3+Q4` giúp tăng gấp đôi mô-men quay thuận

**Câu 152.** Bộ lọc bù (complementary filter) hợp nhất gia tốc kế và con quay hồi chuyển của IMU dựa trên cơ sở nào?

A. Con quay hồi chuyển không bị trôi góc nên tích phân trực tiếp tốc độ góc của nó cho góc tuyệt đối chính xác vô hạn thời gian mà không cần bất kỳ hiệu chuẩn hay bộ lọc bù nào
B. Cả hai cảm biến cùng đo gia tốc nên việc phối trọng số chỉ nhằm mục đích giảm nhiễu lượng tử hóa chứ không cải thiện độ ổn định
C. Gia tốc kế ổn định dài hạn khi tĩnh nhưng nhiễu khi rung; gyro ổn định ngắn hạn nhưng tích phân trôi, nên phối trọng số lớn cho gyro và nhỏ cho gia tốc kế
D. Gia tốc kế đo được góc nghiêng ổn định cả khi rung động mạnh nên chỉ cần tin hoàn toàn vào nó thay vì gyro

**Câu 153.** Khi đánh giá độ ổn định tương đối từ biểu đồ Bode của hàm truyền vòng hở $G(j\omega)$, phát biểu nào ghép đúng cặp khái niệm về tần số cắt và dự trữ ổn định?

A. Dự trữ biên $\text{GM}_{\text{dB}} = +20\log_{10}|G(j\omega_{gc})|$ đo tại tần số cắt biên $\omega_{gc}$ (nơi biên độ bằng $0$ dB), còn dự trữ pha $\text{PM} = 180^\circ - \angle G(j\omega_{pc})$ đo tại tần số cắt pha $\omega_{pc}$ (nơi pha bằng $-180^\circ$).
B. Dự trữ biên $\text{GM}_{\text{dB}} = -20\log_{10}|G(j\omega_{pc})|$ đo tại tần số cắt pha $\omega_{pc}$ (nơi pha bằng $-180^\circ$), còn dự trữ pha $\text{PM} = 180^\circ + \angle G(j\omega_{gc})$ đo tại tần số cắt biên $\omega_{gc}$ (nơi biên độ bằng $0$ dB).
C. Cả dự trữ biên $\text{GM}$ và dự trữ pha $\text{PM}$ đều được đo tại cùng một tần số băng thông $\omega_{BW}$ (nơi biên độ bằng $-3$ dB) và hệ thống ổn định thực tế chỉ cần thỏa mãn $\text{GM} \ge 0$ dB.
D. Dự trữ pha cho biết hệ số khuếch đại có thể tăng thêm trước khi mất ổn định tại $\omega_{pc}$, còn dự trữ biên cho biết độ trễ pha tối đa chịu được tại $\omega_{gc}$ với chuẩn thiết kế $\text{PM} \ge 6^\circ$.

**Câu 154.** Nguyên tắc chọn băng thông cơ cấu chấp hành so với băng thông vòng điều khiển là gì?

A. Băng thông cơ cấu chấp hành càng lớn thì giá thành càng thấp nên luôn chọn cơ cấu có băng thông nhỏ nhất có thể được
B. Cần $\text{BW}_{act}\ge(3\text{–}5)f_{loop}$ để cơ cấu không gây trễ pha mất ổn định; mô-men đỉnh chỉ được hoạt động ngắn hạn tránh quá nhiệt
C. Băng thông cơ cấu chấp hành chỉ cần lớn hơn băng thông cảm biến vị trí là bảo đảm hệ kín luôn ổn định với mọi loại cơ cấu
D. Vùng mô-men đỉnh trên đặc tuyến làm việc được phép hoạt động liên tục dài hạn vì cơ cấu luôn có tản nhiệt đủ tốt để giữ nhiệt độ định mức, nên băng thông vòng điều khiển có thể chọn tùy ý

**Câu 155.** Đánh đổi khi chọn bộ lọc bậc cao và tần số lấy mẫu $f_s$ trong hệ điều khiển số là gì?

A. Lấy mẫu càng nhanh càng tốt vì $f_s$ lớn triệt tiêu mọi trễ vòng lặp và đồng thời làm nhiễu vi phân D giảm về không, nên có thể loại bỏ hẳn bộ lọc anti-aliasing khỏi hệ mà không ảnh hưởng chất lượng tín hiệu
B. Bộ lọc bậc cao cắt gắt hơn nhưng tăng mạnh trễ pha đe dọa dự trữ pha; lấy mẫu quá chậm gây trễ và aliasing, quá nhanh tốn CPU và khuếch đại nhiễu ở khâu D
C. Tần số lấy mẫu không ảnh hưởng tới aliasing miễn là bộ lọc anti-aliasing có mặt nên có thể chọn $f_s$ tùy ý
D. Bộ lọc bậc cao càng cao càng tốt vì nó vừa cắt nhiễu gắt hơn vừa không ảnh hưởng gì tới dự trữ pha của vòng lặp

**Câu 156.** Phát biểu mô tả nào dưới đây về tín hiệu thử chuẩn là ĐÚNG?

A. Tín hiệu ramp giữ nguyên biên độ không đổi trong suốt thời gian khảo sát
B. Tín hiệu tam giác giữ giá trị không đổi sau khi đã tăng tuyến tính
C. Tín hiệu xung (impulse) giảm diện tích khi ta thu hẹp độ rộng xung
D. Tín hiệu xung giữ nguyên diện tích khi thu hẹp độ rộng của nó

**Câu 157.** Phát biểu nào dưới đây nói ĐÚNG về công suất tác động của điều khiển nhị phân và phạm vi áp dụng của nó?

A. Công suất tác động luôn thay đổi mượt theo thời gian nên điều khiển nhị phân hoàn toàn phù hợp với mọi bài toán định vị, kể cả định vị góc chính xác từng phần mười độ
B. Công suất có dạng $P=uP_{\max}$ với $u\in\{0,1\}$, hợp với tiến trình chậm quán tính lớn như lò nhiệt, tủ lạnh nhưng không hợp định vị chính xác cao
C. Vì cơ cấu chỉ bật tắt nên công suất trung bình bằng không và hệ không bao giờ dao động quanh điểm đặt
D. Điều khiển nhị phân chỉ hoạt động được với lò gia nhiệt còn tủ lạnh hay bơm bồn nước bắt buộc phải dùng điều khiển tuyến tính

**Câu 158.** So với dạng PID vị trí truyền thống, ưu điểm nổi bật của cấu trúc PID gia số (incremental / velocity PID) khi lập trình trên hệ thống số là gì?

A. Tự động tính ra cặp thông số $K_u, P_u$ mà không cần thử nghiệm vòng kín hay mô hình hóa đối tượng
B. Loại bỏ hoàn toàn độ trễ lấy mẫu $T$ và luôn đảm bảo hệ ổn định với mọi giá trị $K_p, K_i, K_d$
C. Triệt tiêu vĩnh viễn mọi nhiễu đo tần số cao mà không cần lọc hoặc điều chỉnh hệ số vi phân
D. Không cần lưu tổng tích phân nên dễ chống windup, chuyển chế độ êm (bumpless) và giới hạn tốc độ

**Câu 159.** Từ điều kiện đường bao suy giảm $e^{-t/\tau}\le\Delta$, cặp kết quả nào dưới đây đúng cho thời gian xác lập của hệ bậc một?

A. $\Delta=5\%$ cho $t_s\approx 4\tau$; $\Delta=2\%$ cho $t_s\approx 3\tau$, khi đó $\tau$ là hằng số thời gian của hệ
B. $\Delta=5\%$ cho $t_s=2\tau$; $\Delta=2\%$ cho $t_s=5\tau$
C. $t_s$ không phụ thuộc $\Delta$ và luôn bằng $4.5\tau$
D. $\Delta=5\%$ cho $t_s=\tau\ln 20\approx 3\tau$; $\Delta=2\%$ cho $t_s=\tau\ln 50\approx 4\tau$

**Câu 160.** Trong cầu Wheatstone (nhánh trái gồm $R_1$ trên, $R_2$ dưới; nhánh phải gồm $R_3$ trên, $R_4$ dưới), điều kiện cân bằng và lý do ghép bộ khuếch đại đo lường 3 op-amp (INA) phía sau là gì?

A. Cầu cân bằng khi $R_1 R_3 = R_2 R_4$, và INA dùng để hạ trở kháng đầu vào xuống thấp nhằm tăng dòng chảy qua hai nhánh cầu
B. Cầu cân bằng khi $R_1 R_2 = R_3 R_4$, và INA tự động loại bỏ hoàn toàn hiện tượng chồng phổ trước khi đưa tín hiệu vào ADC
C. Cầu cân bằng khi $R_1 R_4 = R_2 R_3$, và INA mang lại trở kháng vào rất cao, loại nhiễu đồng pha tốt và chỉnh độ lợi bằng một điện trở $R_g$
D. Cầu cân bằng khi $R_1 + R_4 = R_2 + R_3$, và INA giúp chuyển đổi trực tiếp tín hiệu vi sai sang dòng điện chuẩn $4\text{–}20\text{ mA}$

**Câu 161.** Theo nội dung nhập môn điều khiển tự động, lý do nào dưới đây KHÔNG thuộc các lý do ứng dụng điều khiển tự động trong kỹ thuật?

A. Thực hiện được những nhiệm vụ mà con người không thể đảm nhận
B. Giảm tải khối lượng công việc thủ công lặp đi lặp lại cho con người
C. Tăng khối lượng cơ khí và chi phí lắp đặt cho hệ thống
D. Chống nhiễu và thích nghi với sự biến thiên của đối tượng điều khiển

**Câu 162.** Phát biểu nào mô tả đúng nhất vai trò của mô hình toán học và các đặc tính vốn có của đối tượng điều khiển (Plant)?

A. Mô hình toán học chỉ để trang trí hồ sơ kỹ thuật; đặc tính động học chỉ xét vị trí không xét lực
B. Mọi đối tượng công nghiệp đều đáp ứng tức thời không có độ trễ, không quán tính và hoàn toàn tuyến tính
C. Mô hình toán học giúp dự đoán, mô phỏng, phân tích, thiết kế; đối tượng mang trễ, quán tính và phi tuyến
D. Mô hình động lực học (Dynamics) bỏ qua quán tính và lực tác dụng; chỉ cần mô hình hình học là đủ thiết kế

**Câu 163.** Khi tăng riêng lẻ từng hệ số của bộ PID, hệ số nào có tác dụng giảm vọt lố và giảm thời gian xác lập nhưng không triệt tiêu được sai số xác lập?

A. Cả ba hệ số đều có ảnh hưởng giống hệt nhau
B. Hệ số tỷ lệ $K_p$
C. Hệ số tích phân $K_i$
D. Hệ số đạo hàm $K_d$

**Câu 164.** Bổ sung bộ điều khiển PID lý tưởng $G_c(s)=\dfrac{K_d s^2+K_p s+K_i}{s}$ vào đối tượng $G(s)$, cấu trúc vòng kín thay đổi ra sao?

A. Cả hàm truyền hở lẫn hàm truyền kín đều thêm 1 cực tại gốc, còn điểm không của hệ không thay đổi
B. Hàm truyền kín thêm 2 cực tại gốc tọa độ, đồng thời hàm truyền hở được thêm đúng 1 điểm không thực
C. Hàm truyền hở thêm 1 cực tại gốc (nâng Type thêm 1 để xóa $e_{ss}$ nấc), hàm truyền kín thêm 2 điểm không
D. Hàm truyền hở thêm 2 điểm không tại gốc, còn hàm truyền kín giữ nguyên cực cũ và không thêm điểm không nào

**Câu 165.** Cấu trúc các phép quyết định trong lưu đồ điều khiển On-Off có trễ (hysteresis) khác loại không trễ như thế nào?

A. Cả hai loại đều có cấu trúc giống hệt nhau, điểm khác duy nhất là giá trị ngưỡng đặt trước của phần mềm
B. Loại không trễ cần nhiều phép so hơn vì không có dải trễ nên phải kiểm tra từng thời điểm liên tiếp
C. Loại không trễ chỉ cần 1 phép so $y<r$; loại có trễ dùng 2 phép so nối tiếp $y<y_L$ và $y>y_H$, cả hai sai thì giữ nguyên $u$
D. Hai loại đều dùng đúng một phép so duy nhất nhưng thứ tự thực thi các khối khác nhau nên kết quả khác nhau trong từng chu kỳ quét của bộ so sánh

**Câu 166.** Xét đáp ứng thời gian của hệ bậc hai. Phát biểu nào dưới đây ĐÚNG về chế độ làm việc trong thực tế điều khiển?

A. Chế độ quá giảm chấn cho đáp ứng nhanh nhất và luôn không vọt lố
B. Chế độ thiếu giảm chấn phổ biến nhất để đạt tốc độ nhanh dù có vọt lố
C. Chế độ thiếu giảm chấn luôn tiến chậm về giá trị cuối và không dao động
D. Chế độ tới hạn là chế độ được dùng nhiều nhất vì luôn cho tốc độ nhanh nhất

**Câu 167.** Dựa vào dấu của $\text{GM}_{\text{dB}}$ (đơn vị dB) và PM, phát biểu nào dưới đây mô tả ĐÚNG việc đánh giá độ ổn định của hệ kín?

A. Dấu của $\text{GM}_{\text{dB}}$ và PM quyết định độ ổn định nhưng không ảnh hưởng đến chất lượng quá độ của đáp ứng hệ
B. Hệ chỉ ổn định khi cả $\text{GM}_{\text{dB}}$ và PM cùng dương vô cùng lớn, vì dự trữ càng lớn thì tốc độ đáp ứng càng nhanh và không bao giờ bị quá lố
C. Chỉ cần PM dương là hệ ổn định còn $\text{GM}_{\text{dB}}$ âm hoàn toàn không liên quan gì đến độ ổn định của hệ
D. $\text{GM}_{\text{dB}}$, PM dương cho hệ ổn định, bằng không là ổn định biên, âm là mất ổn định; dự trữ lớn giúp ít dao động nhưng đáp ứng chậm hơn

**Câu 168.** Khi giải phương trình vi phân mô tả hệ bằng biến đổi Laplace, lợi ích cốt lõi của phương pháp là gì?

A. Khử hoàn toàn nhu cầu xác định điều kiện đầu của hệ thống
B. Bảo đảm nghiệm thu được luôn chính xác hơn mọi phương pháp số
C. Giải được mọi phương trình vi phân phi tuyến kể cả hệ có tham số biến thiên theo thời gian
D. Đưa phương trình vi phân về phương trình đại số, tránh tích phân trực tiếp

**Câu 169.** Một hệ kín có các nghiệm phương trình đặc trưng là $s=0$ và $s=-1\pm j2$. Hệ này được xếp loại ổn định như thế nào?

A. Mất ổn định vì tồn tại nghiệm bội tại gốc tọa độ của mặt phẳng phức
B. Mất ổn định vì cặp cực phức có phần thực âm làm đáp ứng phân kỳ
C. Ổn định tiệm cận vì mọi nghiệm đều có độ lớn bị chặn khi thời gian tăng
D. Ổn định biên vì có đúng một nghiệm đơn tại gốc, các cực còn lại ở LHP

**Câu 170.** Với điều kiện đầu bằng không, hàm truyền của bộ điều khiển PID lý tưởng có dạng nào?

A. $C(s)=K_p+\dfrac{K_i}{s}+K_d s$
B. $C(s)=K_p+K_d s+\dfrac{K_i}{s}\cdot s^2$
C. $C(s)=\dfrac{K_p}{1+K_i s+K_d s}$
D. $C(s)=K_p\cdot\dfrac{K_i}{s}\cdot K_d s$

**Câu 171.** Phát biểu nào dưới đây về sự phối hợp giữa điều khiển tuần tự và điều khiển biến liên tục là ĐÚNG?

A. Hai hình thức này hoàn toàn thay thế nhau nên chỉ cần chọn một trong hai là đủ cho toàn bộ hệ thống thang máy vận hành
B. Điều khiển biến liên tục thực thi chuỗi bước rời rạc theo thủ tục cố định
C. Điều khiển tuần tự đảm nhiệm việc điều chỉnh mượt biên dạng tốc độ của cabin
D. Thang máy dùng cả hai: logic tuần tự quản lý tầng/cửa/chiều đi, điều khiển liên tục tạo biên dạng tốc độ cabin

**Câu 172.** Phát biểu nào dưới đây về chọn tần số PWM và bản chất điều khiển của BJT và MOSFET là ĐÚNG?

A. Tăng tần số PWM làm dòng gợn $\Delta I$ tăng theo vì chu kỳ ngắn không kịp tích lũy năng lượng vào cảm trở của tải
B. BJT là linh kiện điều khiển bằng điện áp cực Base còn MOSFET điều khiển bằng dòng cực C nên tổn hao chuyển mạch của cả hai hoàn toàn giống nhau và đều cần điện trở giới hạn dòng ở cực điều khiển
C. Tổn hao chuyển mạch của transistor không phụ thuộc tần số đóng cắt nên có thể nâng tần số PWM tùy ý mà không sợ nóng linh kiện
D. Tăng tần số PWM giảm gợn dòng nhưng tăng tổn hao chuyển mạch, chọn $f>20\text{ kHz}$ tránh tiếng rít nghe được; BJT điều khiển bằng dòng $I_B\ge I_C/\beta_f$, MOSFET điều khiển bằng điện áp, tổn hao dẫn $I^2R_{DS(on)}$

**Câu 173.** Trong biểu đồ chức năng tuần tự SFC (Grafcet), bước khởi tạo (initial step), bước thường và chuyển tiếp (transition) lần lượt được ký hiệu như thế nào?

A. Hình thoi viền đơn, hình chữ nhật viền đơn và hình bầu dục khép kín
B. Hình chữ nhật viền đôi, hình chữ nhật viền đơn và một thanh ngang
C. Hình bầu dục viền đôi, hình chữ nhật viền đôi và một mũi tên đi lên
D. Hình chữ nhật viền đơn, hình tròn đặc ruột và hai thanh ngang song song

**Câu 174.** Phát biểu nào dưới đây về tiêu chuẩn Routh–Hurwitz là ĐÚNG?

A. Tiêu chuẩn này cho phép kiểm tra ổn định trực tiếp từ hệ số của đa thức đặc trưng mà không cần giải tìm nghiệm
B. Tiêu chuẩn này bắt buộc phải giải tìm toàn bộ nghiệm của đa thức đặc trưng rồi mới lập được bảng Routh để kết luận
C. Tiêu chuẩn này chỉ áp dụng được cho hệ bậc hai vì với bậc cao hơn luôn cần tìm nghiệm
D. Tiêu chuẩn này chỉ áp dụng cho hệ có mọi hệ số của đa thức đặc trưng khác nhau

**Câu 175.** So sánh chuyển mạch 6 bước của động cơ BLDC với kỹ thuật vi bước (microstepping) của động cơ bước, phát biểu nào dưới đây là ĐÚNG?

A. BLDC xoay từ trường stator từng góc $60^\circ$ theo cảm biến Hall; vi bước cấp dòng sin/cos hai pha giúp quay mịn hơn nhưng giảm mô-men giữ tại mỗi bước
B. Vi bước làm tăng mô-men giữ tại mỗi bước vì dòng hai pha luôn được điều khiển cộng hưởng cực đại tại mọi vị trí quay của rotor
C. Hai kỹ thuật này về bản chất hoàn toàn giống nhau vì cả hai đều dựa vào việc đo chính xác góc quay rotor bằng cảm biến để tổng hợp sóng dòng hình sin hoàn hảo cho các pha
D. BLDC chỉ dùng cảm biến Hall để khởi động, còn khi chạy ở tốc độ định mức việc chuyển mạch hoàn toàn không liên quan tới vị trí rotor thực tế

**Câu 176.** Trong khảo sát đáp ứng thời gian, nhận định nào đúng về tập tín hiệu chuẩn đặt vào (standard reference inputs) và định nghĩa sai số xác lập $e_{ss}$?

A. Tín hiệu Ramp và Sinusoidal không bao giờ xuất hiện trong khảo sát; $e_{ss}$ được đo tại đỉnh vọt lố đầu tiên
B. Chỉ duy nhất tín hiệu Step được dùng để thử hệ; sai số xác lập luôn bằng tổng $r_{ss} + y_{ss}$
C. Tín hiệu chuẩn gồm Step, Ramp, Impulse, Multi-step, Triangle, Sinusoidal; $e_{ss} = \lim_{t\to\infty}(r(t)-y(t))$
D. Tín hiệu Impulse chỉ dùng cho hệ vòng hở phi tuyến; sai số xác lập tính bằng tỉ lệ (%) $y_{peak}/y_{ss}$

**Câu 177.** Hệ số đóng cắt xác lập $D=(r-T_a)/K$ của lò nhiệt đặt ràng buộc gì lên nhiệt độ đặt $r$, và quy trình thiết kế thermostat phần cứng gồm mấy bước nối tiếp?

A. Không có ràng buộc nào vì $D$ có thể lớn hơn 1 nhờ bộ khuếch đại bổ sung đặt thêm phía sau tầng so sánh
B. Vì $D\le 1$ nên $r$ không vượt $T_a+K$; quy trình 4 bước: từ tuổi thọ relay ra $W$, cặp ngưỡng nhiệt, cặp ngưỡng áp, rồi tính $(R_1,R_2,V_{\text{ref}})$ và tầng lái relay
C. Vì $D\le 1$ nên $r$ không vượt $T_a+K$; quy trình 2 bước duy nhất là chọn cặp ngưỡng rồi tính điện trở cảm biến, vì hai bước còn lại chỉ là chọn theo thực hành thông thường
D. Vì $D\ge 0$ nên $r$ phải vượt $T_a+K$; quy trình 3 bước: ngưỡng nhiệt, ngưỡng áp, chọn điện trở định vị

**Câu 178.** Phát biểu nào mô tả đúng nhất bản chất của công nghệ hệ thống điều khiển (Control System Technology)?

A. Nghiên cứu cách hệ thống tự động đạt và duy trì hành vi mong muốn mà không cần người can thiệp liên tục
B. Nghiên cứu cách lập trình giao diện đồ họa giám sát giúp người vận hành tự chỉnh tay từng thông số máy
C. Nghiên cứu cách tối ưu hóa kết cấu cơ khí nhằm giảm khối lượng máy móc mà không dùng thiết bị điện tử
D. Nghiên cứu cách thiết kế mạch khuếch đại công suất cao để tăng cường năng lượng cấp cho mọi phụ tải điện

**Câu 179.** Khi vẽ tiệm cận Bode cho một cực thực $1/(1+j\omega/\omega_p)$ so với một điểm không thực $(1+j\omega/\omega_z)$, quy tắc độ dốc biên độ và độ dốc pha quanh tần số góc ($\omega_p$ hoặc $\omega_z$) được mô tả đúng bởi phương án nào?

A. Cực thực đổi dốc biên độ sang $-20$ dB/dec trên $\omega_p$ và dốc pha $-45^\circ$/dec trong $[\omega_p/10, 10\omega_p]$; điểm không thực ngược lại với dấu dương.
B. Cực thực đổi dốc biên độ sang $-40$ dB/dec trên $\omega_p$ và pha nhảy đột ngột $-90^\circ$ tại $\omega_p$; điểm không thực nhảy đột ngột $+90^\circ$ tại $\omega_z$.
C. Cực thực chỉ đổi dốc pha ở $[\omega_p/2, 2\omega_p]$ từ $0^\circ$ đến $-180^\circ$ mà không ảnh hưởng đến biên độ; điểm không thực giảm biên độ $-20$ dB/dec.
D. Cực thực đổi dốc biên độ sang $+20$ dB/dec trên $\omega_p$ và dốc pha $+45^\circ$/dec trong $[\omega_p/10, 10\omega_p]$; điểm không thực ngược lại với dấu âm.

**Câu 180.** Cách ghép nối nào dưới đây giữa cảm biến và ngõ vào của bộ điều khiển là PHÙ HỢP với bản chất tín hiệu của từng loại?

A. Vòng dòng 4–20 mA qua điện trở tải sang ADC; encoder xung vuông pha vào bộ đếm; IMU số qua I²C/SPI; công tắc hành trình vào ngõ số
B. Vòng dòng 4–20 mA nối thẳng vào ngõ số vì dòng điện chạy qua dây cũng chính là mức logic của bộ điều khiển
C. Công tắc hành trình xuất tín hiệu tương tự mức microvolt nên cần khuếch đại đo lường và lọc rung tiếp xúc trước khi đưa vào ngõ vào số của vi điều khiển
D. Encoder tương đối xuất tín hiệu analog nên bắt buộc phải đi qua ADC trước khi vào bộ đếm xung của bộ điều khiển

**Câu 181.** Phát biểu nào dưới đây về phương trình đặc trưng và giản đồ Cực–Không (pole–zero map) là ĐÚNG?

A. Phương trình đặc trưng $D(s)=0$ xác định độ lợi tĩnh DC của hệ thống kín
B. Nghiệm $D(s)=0$ là các cực quyết định đáp ứng tự nhiên; cực vẽ bằng `×`, điểm không bằng `○`
C. Nghiệm của phương trình đặc trưng $D(s)=0$ chính là các điểm không của hàm truyền kín, quyết định độ ổn định hệ
D. Quy ước chuẩn đánh dấu cực bằng `○` và điểm không bằng `×` trên giản đồ

**Câu 182.** Tính chất động học nào của đối tượng (plant) mô tả mức độ chống lại sự thay đổi nhanh của ngõ vào?

A. Độ lợi (gain) — mức độ mạnh yếu của ngõ ra ứng với ngõ vào
B. Độ trễ (delay) — khoảng thời gian chờ trước khi ngõ ra bắt đầu đáp ứng
C. Quán tính (inertia) — mức chống lại sự thay đổi nhanh của ngõ vào
D. Phi tuyến (nonlinearity) — quan hệ vào ra thay đổi theo điểm làm việc

**Câu 183.** So với sơ đồ khối truyền thống (Block Diagram), đồ thị dòng tín hiệu (Signal Flow Graph - SFG) tuân theo quy ước biểu diễn nào sau đây?

A. Mỗi nút đại diện cho một hàm truyền khối; mỗi nhánh mang tên tín hiệu; nút chỉ thực hiện phép trừ
B. Mỗi nút đại diện cho nguồn năng lượng cấp vào; mỗi nhánh chỉ nối trực tiếp giữa các cảm biến đo
C. Mỗi nút đại diện cho một tín hiệu; mỗi nhánh đại diện một khối truyền đạt; tại nút luôn cộng dương
D. Mỗi nút đại diện cho một bộ cộng có thể đổi dấu tự do; mỗi nhánh chỉ mang tín hiệu sai số đầu vào

**Câu 184.** Nhận định nào sau đây mô tả đúng nhất tác dụng và hạn chế thực tế của khâu vi phân (D) trong bộ điều khiển PID?

A. Lọc sạch nhiễu đo tần số cao ở cảm biến, nhưng luôn làm tăng vọt lố và kéo dài thời gian quá độ
B. Triệt tiêu hoàn toàn sai lệch xác lập $e_{ss}$, nhưng làm hệ mất ổn định ở miền tần số thấp
C. Rút ngắn mạnh sai lệch xác lập khi hệ ổn định, nhưng làm giảm hệ số giảm chấn của đáp ứng
D. Tăng hệ số giảm chấn và giảm độ vọt lố, nhưng dễ khuếch đại nhiễu đo tần số cao và không xóa $e_{ss}$

**Câu 185.** Trong định nghĩa biến đổi Laplace một phía $F(s) = \int_{0}^{\infty} f(t)e^{-st}dt$ dùng cho phân tích hệ thống điều khiển, giả thiết nào được áp dụng cho tín hiệu thời gian và biến $s$?

A. Xét $f(t)$ rời rạc theo chu kỳ mẫu $T$, và $s$ là biến nguyên không âm
B. Xét $f(t)=0$ với mọi $t<0$, và $s = \sigma + j\omega$ là biến phức gồm thực và ảo
C. Xét $f(t)$ tuần hoàn trên $(-\infty,\infty)$, và $s = j\omega$ chỉ nhận giá trị thuần ảo
D. Xét $f(t)=0$ với mọi $t>0$, và $s = \sigma$ chỉ nhận giá trị thực dương

**Câu 186.** Sau khi giải ra bộ thông số điều khiển bằng phương pháp gán cực, quy trình thiết kế đúng phải làm gì tiếp theo?

A. Chỉ cần kiểm tra ổn định bằng Routh–Hurwitz, không cần mô phỏng đáp ứng nấc của hệ
B. Kiểm tra ổn định và mô phỏng đáp ứng nấc; nếu chưa đạt chỉ tiêu thì quay lại thiết kế cực
C. Chuyển thẳng sang triển khai phần cứng, bỏ qua mô phỏng vì kết quả đại số đã chính xác
D. Kết luận ngay vì phép đồng nhất hệ số đã bảo đảm mọi chỉ tiêu thiết kế đạt chính xác

**Câu 187.** Trong phương trình mô tả chuyển động quay, đạo hàm bậc nhất $\dot{\theta}=\omega$ và đạo hàm bậc hai $\ddot{\theta}=\alpha$ lần lượt biểu diễn ý nghĩa vật lý nào?

A. Lần lượt là gia tốc góc và vận tốc góc của trục quay
B. Lần lượt là vị trí góc và gia tốc góc của trục quay
C. Tốc độ biến thiên của vị trí và tốc độ biến thiên của vận tốc
D. Lần lượt là vận tốc tuyến tính và gia tốc tuyến tính của tải cơ khí

**Câu 188.** Xét mạch Schmitt trigger đảo (inverting, đưa $V_{\text{in}}$ vào ngõ vào đảo $-$; $R_1$ nối ngõ $+$ với GND/$V_{\text{ref}}$, $R_2$ hồi tiếp từ $V_{\text{out}}$ về ngõ $+$) dùng hồi tiếp dương, phát biểu nào mô tả đúng công thức độ rộng vùng trễ giữa nguồn đối xứng và nguồn đơn cực?

A. Với $k = R_1/(R_1+R_2)$, nguồn đối xứng $\pm V_{\text{sat}}$ cho $\Delta V = 2V_{\text{sat}}k$, còn nguồn đơn cực $0\text{–}V_{\text{out}}$ cho $V_H - V_L = V_{\text{out}}k$
B. Nguồn đối xứng $\pm V_{\text{sat}}$ có $\Delta V = V_{\text{sat}}k$, còn nguồn đơn cực $0\text{–}V_{\text{out}}$ có $\Delta V = 2V_{\text{out}}k$ với $k = R_2/(R_1+R_2)$
C. Mạch Schmitt trigger đảo dùng hồi tiếp âm nên hai ngưỡng $V_H$ và $V_L$ luôn trùng nhau tại đúng điện áp tham chiếu $V_{\text{ref}}$
D. Cả hai cấu hình nguồn đối xứng và nguồn đơn cực đều dùng hệ số phân áp giống nhau và luôn có $V_H - V_L = 2V_{\text{sat}}k$

**Câu 189.** Cơ sở nào dưới đây của việc xấp xỉ hệ bậc cao bằng mô hình bậc 2 chuẩn trong thiết kế gán cực?

A. Cặp cực gần trục ảo nhất quyết định hành vi quá độ chủ đạo nên có thể bỏ qua các cực xa hơn
B. Các cực càng xa trục ảo ở nửa trái thì thành phần $e^{p_i t}$ của chúng tắt càng chậm theo thời gian
C. Các cực ở nửa phải luôn chiếm ưu thế nên mô hình bậc 2 chỉ cần giữ lại các cực đó
D. Mọi cực của hệ bậc cao đều nằm trên đường tròn bán kính $\omega_n$ nên tương đương nhau về tốc độ

**Câu 190.** Trong cơ cấu đánh giá điểm của môn học ME2009 (Công nghệ hệ thống điều khiển), cách phân bổ tỷ trọng nào sau đây là chính xác?

A. Thi cuối kỳ tự luận 50% (90 phút), thi giữa kỳ 20%, thí nghiệm xưởng 20%, bài tập lớn 10%
B. Thi cuối kỳ trắc nghiệm 40% (70 phút), thi giữa kỳ 20%, thí nghiệm xưởng 25%, bài tập lớn 15%
C. Thi cuối kỳ trắc nghiệm 50% (70 phút), thí nghiệm xưởng 30%, bài tập lớn 20%, thi giữa kỳ 0%
D. Thi cuối kỳ trắc nghiệm 60% (60 phút), thí nghiệm xưởng 20%, bài tập lớn 20%, thi giữa kỳ 0%

**Câu 191.** Cách ghép nào dưới đây giữa cảm biến và dạng tín hiệu ngõ ra của nó là ĐÚNG?

A. Biến trở (potentiometer) — dãy xung số theo vị trí trục quay
B. Mã trục quay (encoder) — dãy xung số tỉ lệ với góc quay trục
C. Cảm biến lực (load cell) — tín hiệu khí nén thay đổi theo lực tác dụng
D. Mã trục quay (encoder) — tín hiệu tương tự liên tục theo biến thiên

**Câu 192.** Nguyên nhân trực tiếp gây hiện tượng giật vi phân (derivative kick) và cách khắc phục phổ biến nhất trong cấu trúc PID thực tế là gì?

A. Do tín hiệu đặt $r(t)$ đổi bậc thang làm đạo hàm sai lệch vọt cao; khắc phục bằng $-dy(t)/dt$
B. Do tích phân cộng dồn quá lớn khi bão hòa, khắc phục bằng cách kẹp giới hạn đầu ra bộ điều khiển
C. Do trễ truyền thông giữa cảm biến và bộ chấp hành, khắc phục bằng cách bỏ hoàn toàn khâu tỷ lệ $K_p$
D. Do nhiễu tải tác động vào đối tượng, khắc phục bằng cách tăng gấp đôi hằng số tích phân $K_i$

**Câu 193.** Cách ghép nào dưới đây giữa nền tảng thực thi điều khiển tuần tự và đặc điểm của nó là ĐÚNG?

A. PLC — lập trình Ladder/SFC/Structured Text, I/O bền bỉ cho máy công nghiệp
B. Relay logic — lập trình được Ladder/SFC, hỗ trợ quy trình công nghiệp phức tạp
C. Vi điều khiển — mô-đun I/O công nghiệp đắt tiền, chuẩn cho dây chuyền lớn
D. Vi điều khiển — đấu dây cứng bằng cầu chì, hầu như không linh hoạt

**Câu 194.** So sánh IC điều khiển động cơ L298 và DRV8871 cùng cách chọn tầng công suất theo loại tải, phát biểu nào dưới đây là ĐÚNG?

A. Động cơ một chiều chỉ cần 3 cầu H đầy đủ còn động cơ bước 2 pha chỉ cần một MOSFET đơn vì chúng có cùng cấu trúc cuộn dây bên trong
B. DRV8871 không cần mạch lái cổng tích hợp vì MOSFET của nó được điều khiển bằng dòng cực C liên tục từ đầu vào điều khiển của vi điều khiển
C. Cả hai IC đều dùng công nghệ bán dẫn tương đương nhau nên chỉ khác nhau về giá thành, không khác nhau về sụt áp hay tỏa nhiệt khi mang dòng, và số lượng cầu H cần dùng chỉ phụ thuộc số nguồn áp có trên board mạch
D. L298 dùng BJT nên sụt áp $2\text{–}4\text{ V}$ tỏa nhiệt cao; DRV8871 dùng MOSFET $R_{on}$ nhỏ, có dead time chống chập nhánh; bước 2 pha cần 2 cầu H, BLDC 3 pha cần 3 nửa cầu, động cơ DC quay 1 chiều chỉ 1 MOSFET + flyback

**Câu 195.** Xét đối tượng hở có cực bên phải $G(s)=\dfrac{1}{s(s-2)(s+4)}$. Phát biểu nào dưới đây về khả năng ổn định hóa hệ kín này bằng hồi tiếp tỷ lệ thuần là ĐÚNG?

A. Hồi tiếp tỷ lệ thuần luôn ổn định hóa được hệ với mọi giá trị khuếch đại $K>0$
B. Cần dùng bộ điều khiển PD hoặc PID để đưa mọi phần tử cột 1 của bảng Routh về dương
C. Chỉ cần chọn giá trị khuếch đại $K$ đủ nhỏ thì hồi tiếp tỷ lệ thuần sẽ ổn định hóa được hệ kín
D. Chỉ cần thêm bộ lọc thông thấp vào ngõ ra là hồi tiếp tỷ lệ thuần sẽ đủ ổn định hệ

**Câu 196.** Phát biểu nào dưới đây về các tham số của dạng chuẩn hàm truyền là ĐÚNG?

A. Cả $\omega_n$ và $\zeta$ đều là độ lợi tĩnh của hệ bậc hai ở chế độ hài hòa
B. $\zeta$ quyết định giá trị xác lập của hệ bậc một ứng với tín hiệu vào nấc
C. $K$ là độ lợi tĩnh DC, $\tau$ quyết định tốc độ xác lập; hệ bậc 2 đặc trưng bởi $\omega_n,\zeta$
D. $\tau$ là ngõ ra xác lập ứng với nấc đơn vị, còn $K$ là hằng số thời gian quyết định tốc độ xác lập của hệ

**Câu 197.** Với hàm truyền nhánh thuận $G(s)$ và nhánh hồi tiếp $H(s)$, nhận định nào đúng về công thức hàm truyền vòng kín $\frac{Y(s)}{R(s)}$?

A. Cả hồi tiếp âm lẫn hồi tiếp dương đều có chung mẫu số $1 + G(s)H(s)$ và chỉ đổi dấu tử số
B. Hồi tiếp âm cho mẫu số $1 + G(s)H(s)$ vì sai số $E(s) = R(s) - H(s)Y(s)$ chuyển vế sang trái
C. Hồi tiếp dương cho mẫu số $1 + G(s)H(s)$ vì tín hiệu hồi tiếp cộng dồn cùng dấu với $R(s)$
D. Hồi tiếp âm cho mẫu số $1 - G(s)H(s)$ vì tín hiệu hồi tiếp bị trừ đi tại bộ cộng đầu vào

**Câu 198.** Cầu đo RTD cấu hình 3 dây bù điện trở dây dẫn hoạt động theo cơ chế nào và triệt tiêu sai số chính xác trong điều kiện nào?

A. Cơ chế 3 dây chỉ phát huy tác dụng khi nhiệt độ môi trường không đổi, còn khi nhiệt độ thay đổi phải dùng lại cầu 4 dây Kelvin
B. Dây thứ ba được dùng để đo biên độ nguồn cầu theo thời gian thực nên cầu không cần cân bằng vẫn cho kết quả chính xác tuyệt đối trong toàn dải đo mà không cần bất kỳ hiệu chuẩn nào
C. Cả ba dây dẫn đều đặt trong ba nhánh của cầu nên sụt áp trên mọi dây tự triệt tiêu ở mọi điểm làm việc của cầu
D. Hai dây đặt vào hai nhánh đối xứng để sụt áp dây tự triệt tiêu, dây còn lại vào đầu đo có trở kháng cao; triệt tiêu chính xác chỉ tại điểm cầu cân bằng

**Câu 199.** Phát biểu nào sau đây nêu đúng tính chất lọc (sifting property) của hàm xung đơn vị $\delta(t)$ và mối liên hệ với hàm truyền $G(s)$ của hệ thống?

A. Tích phân $\int_0^\infty f(t)\delta(t)dt$ luôn bằng $0$, và đáp ứng xung chỉ tồn tại khi đầu vào là hàm nấc
B. Tích phân $\int_0^\infty f(t)\delta(t)dt$ luôn bằng $\infty$, và đáp ứng xung bằng tích $G(s)$ với $1/s$
C. Tích phân $\int_0^\infty f(t)\delta(t)dt$ bằng $f(\infty)$, và đáp ứng xung luôn bằng đạo hàm bậc nhất của $G(s)$
D. $\int_0^\infty f(t)\delta(t)dt = f(0)$, và đáp ứng xung miền thời gian là $\mathcal{L}^{-1}\{G(s)\}$

**Câu 200.** Đối với đáp ứng tần số của hệ thống bậc hai chuẩn có hệ số tắt dần $\zeta > 0$, nhận định nào mô tả đúng điều kiện xuất hiện đỉnh cộng hưởng $M_r$ và xu hướng của nó?

A. Chỉ xuất hiện khi $\zeta < 1/\sqrt{2}$ ($\approx 0.707$); khi $\zeta$ giảm dần thì $M_r$ tăng lên còn $\omega_r$ tiến về $\omega_n$.
B. Đỉnh cộng hưởng chỉ xuất hiện khi $\zeta > 1/\sqrt{2}$ (khoảng $0.707$), và khi $\zeta$ tăng lớn dần thì giá trị $M_r$ tăng lên còn $\omega_r$ giảm về không.
C. Đỉnh cộng hưởng chỉ xuất hiện khi hệ có $\zeta = 1$, lúc đó tần số cộng hưởng đúng bằng $\omega_n$ và giá trị đỉnh cộng hưởng đạt cực tiểu tuyệt đối.
D. Đỉnh cộng hưởng luôn tồn tại với mọi $\zeta > 0$, trong đó tần số cộng hưởng $\omega_r$ luôn lớn hơn $\omega_n$ và biên độ $M_r$ không phụ thuộc vào $\zeta$.

---

# PHẦN ĐÁP ÁN VÀ GIẢI THÍCH CHI TIẾT

## Bảng Tra Nhanh Đáp Án (200 Câu)

| Câu | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 | +9 | +10 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1–10** | A | D | D | B | D | A | C | C | B | A |
| **11–20** | C | D | B | B | B | D | D | A | A | C |
| **21–30** | C | D | D | B | A | B | B | C | A | D |
| **31–40** | C | C | C | A | D | B | D | C | C | A |
| **41–50** | A | D | B | C | A | A | B | A | B | B |
| **51–60** | C | B | D | B | A | D | C | B | A | C |
| **61–70** | D | B | A | D | C | D | B | D | D | A |
| **71–80** | D | D | B | A | B | C | B | B | C | C |
| **81–90** | A | C | A | D | B | A | D | B | C | D |
| **91–100** | A | C | C | A | C | A | B | C | A | D |
| **101–110** | D | A | A | A | B | B | C | D | A | C |
| **111–120** | A | D | C | D | C | B | B | B | A | D |
| **121–130** | B | A | C | B | B | A | C | D | A | B |
| **131–140** | C | C | A | D | C | B | D | A | C | D |
| **141–150** | D | D | C | A | C | D | C | A | B | B |
| **151–160** | A | C | B | B | B | D | B | D | D | C |
| **161–170** | C | C | D | C | C | B | D | D | D | A |
| **171–180** | D | D | B | A | A | C | B | A | A | A |
| **181–190** | B | C | C | D | B | B | C | A | A | C |
| **191–200** | B | A | A | D | B | C | B | D | D | A |

## Giải Thích Chi Tiết Và Trích Dẫn Nguồn

- **Câu 1 — Đáp án: A** *(Độ khó: Trung bình)* — NTC giảm điện trở mạnh phi tuyến ($\approx -4\%/^\circ\text{C}$) do tăng hạt tải; Pt100 tăng tuyến tính $0.385\,\Omega/^\circ\text{C}$ dải $-200\text{–}850^\circ\text{C}$; thermocouple theo hiệu ứng Seebeck dải rộng nhất nhưng phải bù cold-junction; LM35 cho $10\text{ mV}/^\circ\text{C}$. — **[Nguồn: Lecture 12 – Mục 12.2 / Slide 25, 27, 35–37]**
- **Câu 2 — Đáp án: D** *(Độ khó: Khó)* — Một điểm dễ nhầm lẫn là lệnh PWM chia dải điều khiển theo số khoảng giữa các mức ($\Delta = \text{range}/(N_{\text{levels}} - 1)$), trong khi bước lượng tử chuẩn của bộ DAC $N$-bit (tương tự ADC) được định nghĩa chặt chẽ theo $2^N$ ($\text{LSB} = V_{\text{ref}}/2^N$, $V_{\text{out}} = V_{\text{ref}} D/2^N$). Khi giữ không đổi giá trị số trong suốt chu kỳ lấy mẫu $T$, khối ZOH tạo trễ pha trung bình xấp xỉ $e^{-sT/2}$ (trễ $T/2$, không phải bù sớm pha hay chỉ sinh ra khi có lọc RC). — **[Nguồn: Lecture 13 – Mục 13.3, 13.5 / Slide 44, 70–71, 77]**
- **Câu 3 — Đáp án: D** *(Độ khó: Trung bình)* — $t_s$ là thời điểm đáp ứng đi vào và ở lại vĩnh viễn trong dải dung sai quanh giá trị xác lập, không phải lần cắt đầu tiên nếu sau đó còn vọt ra ngoài; đây là điểm dễ nhầm nhất khi định nghĩa chặt chẽ. — **[Nguồn: Lecture 4 – Mục 4 / Slide 28–29]**
- **Câu 4 — Đáp án: B** *(Độ khó: Dễ)* — LVDT làm việc không tiếp xúc (sơ cấp kích AC, lõi sắt từ di chuyển làm đổi điện áp thứ cấp) nên không mòn, phân giải rất cao; biến trở mòn cơ khí + nhiễu tiếp xúc, tachogenerator cho $V=K_t\omega$ đổi dấu theo chiều quay và mòn chổi than, có gợn áp. — **[Nguồn: Lecture 12 – Mục 12.2 / Slide 15–16, 23–24]**
- **Câu 5 — Đáp án: D** *(Độ khó: Trung bình)* — Bộ PI cân bằng giữa tốc độ và độ chính xác nên được dùng trong hầu hết vòng điều khiển công nghiệp; PD chỉ hợp đối tượng nhanh ít nhiễu, P thuần không xóa được sai số xác lập, D hầu như không bao giờ dùng độc lập. — **[Nguồn: Lecture 5 – Mục 2 / Slide 14, 17]**
- **Câu 6 — Đáp án: A** *(Độ khó: Dễ)* — Trong chế độ xác lập hình sin của hệ LTI ổn định, tần số được bảo toàn: $y_{ss}(t) = X|G(j\omega)|\sin(\omega t + \angle G(j\omega))$. Các phương án nhiễu làm biến đổi tần số đầu ra, cho rằng có sóng hài phi tuyến, hoặc nhầm lẫn với đáp ứng hằng số ở $\omega = 0$. — **[Nguồn: Lecture 11 – Mục 11.2 / Slide 9–10]**
- **Câu 7 — Đáp án: C** *(Độ khó: Dễ)* — Hệ số thực của đa thức đặc trưng bắt buộc cực phức xuất hiện theo cặp liên hợp $\sigma\pm j\omega$ đối xứng qua trục thực; cực đơn lẻ hay cặp phần ảo khác độ lớn đều bất khả thi về mặt toán học. — **[Nguồn: Lecture 9 – Mục 9.2 / Slide 11]**
- **Câu 8 — Đáp án: C** *(Độ khó: Trung bình)* — Heater chỉ sinh nhiệt theo hiệu ứng Joule $P = V^2/R$ bất kể chiều dòng điện; ngược lại mô-đun Peltier bơm nhiệt thuận nghịch khi đảo chiều dòng nhưng luôn tỏa ở mặt nóng tổng nhiệt lượng $Q_h = Q_c + P_{\text{el}}$, đòi hỏi tản nhiệt hiệu quả để tránh quá nhiệt và sụt giảm $\text{COP} = Q_c/P_{\text{el}}$. Các phương án nhiễu nhầm heater thành tải phản kháng/làm lạnh được, hoặc bỏ qua lượng nhiệt $P_{\text{el}}$ cần tản trên Peltier. — **[Nguồn: Lecture 13 – Mục 13.2 / Slide 38–40]**
- **Câu 9 — Đáp án: B** *(Độ khó: Dễ)* — Mã Gray có tính chất hai giá trị liên tiếp chỉ thay đổi đúng $1$ bit, do đó tại biên chuyển tiếp giữa hai ô mã đĩa encoder không xảy ra hiện tượng nhiều bit đổi không đồng thời gây giá trị sai lớn như mã nhị phân tự nhiên. Các phương án nhiễu nhầm sang giải mã vuông pha $\times 4$, tốc độ ADC Sigma-Delta, hoặc cơ chế ghi nhớ vị trí khi mất nguồn vốn chung cho mọi encoder tuyệt đối. — **[Nguồn: Lecture 12 – Mục 12.2 / Slide 21]**
- **Câu 10 — Đáp án: A** *(Độ khó: Dễ)* — Stepper vòng hở: rẻ, không cần cảm biến, nhưng mô-men suy giảm nhanh ở tốc độ cao và dễ mất bước khi quá tải (hợp máy in 3D); servo vòng kín dùng encoder/resolver giữ mô-men tốt ở tốc độ cao, tự bù, không mất bước (hợp khớp robot công nghiệp). — **[Nguồn: Lecture 13 – Mục 13.2 / Slide 25–26]**
- **Câu 11 — Đáp án: C** *(Độ khó: Khó)* — Định lý giá trị cuối (FVT) chỉ hợp lệ khi toàn bộ điểm cực của $sF(s)$ nằm trong nửa trái mở mặt phẳng phức (tức $\operatorname{Re}(p)<0$, cho phép $F(s)$ có tối đa một cực đơn tại $s=0$ vì bị nhân $s$ triệt tiêu). Nếu còn cực trên trục ảo (như $\sin \omega t$) hay bên phải trục ảo, kết quả giới hạn sẽ sai lệch. — **[Nguồn: Lecture 7 – Mục 7.3 / Slide 21]**
- **Câu 12 — Đáp án: D** *(Độ khó: Trung bình)* — Bão hòa tích phân xảy ra vì đối tượng đã đạt giới hạn vật lý nhưng bộ tích phân vẫn cộng dồn sai số, thoát bão hòa phải "giải phóng" phần tích lũy nên vọt lố lớn kéo dài; cách chống gồm clamping, back-calculation và trọng số tín hiệu đặt. — **[Nguồn: Lecture 5 – Mục 6 / Slide 39, 41]**
- **Câu 13 — Đáp án: B** *(Độ khó: Trung bình)* — Đáp ứng nấc đơn vị hệ bậc nhất là $y(t) = K(1 - e^{-t/\tau})$. Khi $t = \tau$, $y(\tau) = K(1 - e^{-1}) \approx 0.632K$, và thời gian xác lập $T_s \approx 4\tau$ (hoặc $4\text{–}5\tau$). Hệ bậc nhất không có vọt lố hay dao động, và $36.8\%$ là sai số còn lại $e^{-1}$, không phải giá trị $y(\tau)$. — **[Nguồn: Lecture 4 – Mục 1 / Slide 6–7]**
- **Câu 14 — Đáp án: B** *(Độ khó: Dễ)* — Theo tiêu chuẩn Routh–Hurwitz, số lần đổi dấu dọc cột đầu tiên của bảng Routh đúng bằng số cực (nghiệm mẫu số) nằm ở nửa phải mặt phẳng phức (RHP); hệ ổn định khi không có lần đổi dấu nào. Các phương án nhiễu nhầm sang số cực thực âm, số cặp cực phức nửa trái, hoặc số cực trên trục ảo. — **[Nguồn: Lecture 9 – Mục 9.5 / Slide 33]**
- **Câu 15 — Đáp án: B** *(Độ khó: Dễ)* — Bộ điều khiển thực hiện đúng chuỗi 3 bước: 1. So sánh (COMPARE) giá trị đặt với phản hồi, 2. Quyết định (DECIDE) hướng hành động xử lý, và 3. Tính toán (COMPUTE) giá trị lệnh điều khiển. Các phương án khác đảo thứ tự giữa quyết định và tính toán. — **[Nguồn: Lecture 3 – Mục 3.4 / Slide 24]**
- **Câu 16 — Đáp án: D** *(Độ khó: Trung bình)* — Cặp cực phức đóng góp gấp đôi một cực thực nên tạo độ dốc $-40$ dB/dec khi $\omega > \omega_n$ và pha chuyển từ $0^\circ$ qua $-90^\circ$ (tại $\omega_n$) xuống $-180^\circ$. Các phương án nhiễu nhầm sang đặc tính cực thực bậc nhất ($-20$ dB/dec, $-90^\circ$), nhầm dấu sang cặp điểm không phức ($+40$ dB/dec, $+180^\circ$), hoặc mô tả phi lý. — **[Nguồn: Lecture 11 – Mục 11.3 / Slide 23, 26, 35]**
- **Câu 17 — Đáp án: D** *(Độ khó: Trung bình)* — Từ $a_n y^{(n)}+\dots+a_0 y = b_m u^{(m)}+\dots+b_0 u$ với điều kiện đầu bằng không, rút ra $(a_n s^n+\dots+a_0)Y(s)=(b_m s^m+\dots+b_0)U(s)$, suy ra $G(s)=Y(s)/U(s)=(b_m s^m+\dots+b_0)/(a_n s^n+\dots+a_0)$. Vì vậy hệ số đầu vào nằm ở tử số, hệ số đầu ra nằm ở mẫu số. — **[Nguồn: Lecture 8 – Mục 8.2 / Slide 12]**
- **Câu 18 — Đáp án: A** *(Độ khó: Dễ)* — Trong điều khiển vòng hở, hành động điều khiển độc lập với ngõ ra nên không thể tự sửa sai số hay kháng nhiễu; chất lượng phụ thuộc vào việc hiệu chuẩn trước. Các phương án còn lại mô tả cơ chế phản hồi của hệ vòng kín hoặc gán tính năng không tồn tại cho hệ vòng hở. — **[Nguồn: Lecture 2 – Mục 2.2 / Slide 11]**
- **Câu 19 — Đáp án: A** *(Độ khó: Trung bình)* — Trạng thái (State) đại diện cho tình huống hoạt động được duy trì của hệ; sự kiện (Event) xuất hiện tức thời và không tự lưu giữ; điều kiện chuyển (Transition condition) là tổ hợp logic AND/OR của các sự kiện/tín hiệu để cho phép rời trạng thái. Các đáp án nhiễu tráo ngược đặc tính duy trì hoặc đánh đồng sai khái niệm. — **[Nguồn: Lecture 6 – Mục 6.3 / Slide 16–18]**
- **Câu 20 — Đáp án: C** *(Độ khó: Trung bình)* — `clc` chỉ làm sạch màn hình Command Window mà vẫn giữ nguyên dữ liệu trong Workspace, còn `whos` liệt kê các biến hiện có kèm thông tin chi tiết. Các phương án nhiễu gán nhầm chức năng của `clear`, `close all`, `help`, `ones`, `size` và `plot`. — **[Nguồn: Lecture 1 – Mục 1.5 / Slide 32]**
- **Câu 21 — Đáp án: C** *(Độ khó: Khó)* — Công thức $POT = e^{-\zeta\pi/\sqrt{1-\zeta^2}} \times 100\%$ giả định hệ bậc hai thuần không có điểm không. Bộ PD đưa thêm điểm không $z = -K_p/K_d$ vào tử số vòng kín, làm tăng tốc độ đáp ứng ban đầu và khiến vọt lố thực tế vượt xa dự đoán lý thuyết. Các phương án nhiễu nhầm sang cực trục ảo, điều kiện cực thực, hoặc phủ nhận việc gán cực đổi $\zeta$. — **[Nguồn: Lecture 10 – Mục 4 / Slide 29, 31]**
- **Câu 22 — Đáp án: D** *(Độ khó: Trung bình)* — Với tiến trình làm lạnh, máy nén bật ON khi nhiệt độ vượt ngưỡng trên $y>y_H$, tắt OFF khi giảm xuống dưới ngưỡng dưới $y<y_L$, giữ nguyên trạng thái trong dải trễ $[y_L, y_H]$ — ngược chiều hoàn toàn so với lò gia nhiệt (bật khi $y<y_L$). — **[Nguồn: Lecture 14 – Mục 14.2 / Slide 22]**
- **Câu 23 — Đáp án: D** *(Độ khó: Khó)* — Cực không trội quá gần ($2\times$) vẫn đóng góp đáng kể nên đáp ứng thực biến dạng rõ so với dự đoán bậc 2 (chậm $t_p$, hoặc $POT$ vượt chỉ tiêu do zero của PID); đẩy ra $5\times$ mới khớp chặt chỉ tiêu thiết kế. — **[Nguồn: Lecture 10 – Mục 4, 6 / Slide 34, 44–45]**
- **Câu 24 — Đáp án: B** *(Độ khó: Dễ)* — Băng thông $\omega_{BW}$ được xác định bởi $|G(j\omega_{BW})| = \frac{1}{\sqrt{2}}|G(0)| \approx 0.707|G(0)|$, tức $20\log_{10}(0.707) \approx -3$ dB. Các phương án nhiễu nhầm sang mức suy giảm $-6$ dB ($0.5$), $-20$ dB ($0.1$), hoặc định nghĩa tần số cắt pha $\omega_{pc}$. — **[Nguồn: Lecture 11 – Mục 11.4 / Slide 44]**
- **Câu 25 — Đáp án: A** *(Độ khó: Trung bình)* — Nhiễu giật trên tín hiệu điều khiển là dấu hiệu khâu đạo hàm khuếch đại nhiễu, cần giảm $K_d$ hoặc lọc tín hiệu đạo hàm; quy tắc chỉnh là chỉ đổi từng hệ số một bằng bước nhỏ và kiểm tra cả đổi setpoint lẫn nhiễu tải. — **[Nguồn: Lecture 5 – Mục 4 / Slide 23–24, 26]**
- **Câu 26 — Đáp án: B** *(Độ khó: Trung bình)* — Symbolic toolbox đòi hỏi khai báo `syms t s` trước khi dùng `laplace`/`ilaplace`; `feedback(Kp*G,1)` là vòng hồi tiếp âm đơn vị ($H=1$); `tf(num,den)` nhận hai vector hệ số đa thức tử và mẫu không bắt buộc cùng chiều dài. — **[Nguồn: Lecture 7 – Mục 7.5 / Slide 33–37]**
- **Câu 27 — Đáp án: B** *(Độ khó: Trung bình)* — Biến điều khiển của trạm bơm là áp suất đầu ra cần giữ ở giá trị đặt, còn độ dày đường ống là thuộc tính cố định của mạng cấp nước; bơm cùng biến tần là cơ cấu chấp hành, cảm biến áp suất là phần tử đo, lưu lượng tiêu thụ thay đổi là nhiễu. — **[Nguồn: Lecture 2 – Mục 2.6, 2.8 / Slide 36, 47–48]**
- **Câu 28 — Đáp án: C** *(Độ khó: Dễ)* — Nhiệt độ là đại lượng điều khiển điển hình của lò nhiệt, còn mức chất lỏng là bài toán của bồn chứa nước; hai cặp này bị hoán đổi cho nhau nên phương án này sai bản chất. — **[Nguồn: Lecture 1 – Mục 1.4 / Slide 15–24]**
- **Câu 29 — Đáp án: A** *(Độ khó: Trung bình)* — Việc mọi hệ số cùng dấu và đầy đủ chỉ là điều kiện cần: hễ vi phạm (thiếu hệ số hoặc đổi dấu) ta loại ngay tính ổn định, nhưng khi thỏa mãn thì với hệ bậc cao vẫn phải lập bảng Routh để kiểm tra điều kiện đủ. Các phương án nhiễu nâng nhầm thành điều kiện đủ mọi bậc, coi là thủ tục hình thức, hoặc gán sai chức năng đếm cực RHP. — **[Nguồn: Lecture 9 – Mục 9.5 / Slide 27]**
- **Câu 30 — Đáp án: D** *(Độ khó: Dễ)* — RC servo tiêu chuẩn giải mã độ rộng xung mức cao trên chu kỳ cố định $20\text{ ms}$ ($50\text{ Hz}$) theo quan hệ $\theta = 180^\circ\frac{t - 1\text{ ms}}{1\text{ ms}}$: $1.0\text{ ms} \to 0^\circ$, $1.5\text{ ms} \to 90^\circ$ và $2.0\text{ ms} \to 180^\circ$. Góc quay không điều khiển bằng biên độ áp $0\text{–}10\text{ V}$, không đổi tần số lên $20\text{ kHz}$ (vốn dành cho PWM điều tốc động cơ DC), và không đảo cực nguồn nuôi. — **[Nguồn: Lecture 13 – Mục 13.2 / Slide 27]**
- **Câu 31 — Đáp án: C** *(Độ khó: Dễ)* — Hình thoi (Decision) dùng kiểm tra điều kiện Yes/No để phân nhánh hoặc tạo vòng lặp chờ; oval đánh dấu đầu/cuối quy trình, chữ nhật thực thi hành động/ngõ ra, mũi tên chỉ hướng dòng chứ không kiểm tra điều kiện. — **[Nguồn: Lecture 6 – Mục 4 / Slide 22–23]**
- **Câu 32 — Đáp án: C** *(Độ khó: Khó)* — Trong case study điều tốc động cơ DC, nhiễu tác động vào quá trình (disturbance) là mô-men tải; trọng lượng vỏ động cơ là hằng số cơ khí còn nhiễu EMI trên dây encoder thuộc nhóm nhiễu đo (measurement noise), không phải nhiễu quá trình. — **[Nguồn: Lecture 3 – Mục 3.6–3.7 / Slide 33–34, 35–43]**
- **Câu 33 — Đáp án: C** *(Độ khó: Dễ)* — Trong miền thời gian, đáp ứng hệ thống được viết $y(t) = y_{tr}(t) + y_{ss}(t)$, gồm đáp ứng quá độ (transient) thể hiện quá trình chuyển tiếp và đáp ứng xác lập (steady-state) còn lại khi thời gian tiến về vô cùng. Các cặp phân tách khác không phải là phép cộng cấu thành $y(t)$. — **[Nguồn: Lecture 4 – Mục 1 / Slide 5]**
- **Câu 34 — Đáp án: A** *(Độ khó: Trung bình)* — Độ trễ tĩnh (hysteresis) được định nghĩa theo độ lệch lớn nhất $\Delta_{\max}$ giữa đường đặc tính khi tăng đầu vào và khi giảm đầu vào, thường biểu diễn bằng $\Delta_{\max}/\text{FS} \times 100\%$. Hiệu chuẩn 1 điểm chỉ hiệu chỉnh được offset (chứ không khử được gain), còn hiệu chuẩn 2 điểm mới hiệu chỉnh được cả offset và gain (hệ số góc), không dùng để lọc nhiễu tần số cao; sai số tuyến tính là độ lệch cực đại so với đường thẳng lý tưởng chứ không chỉ do dây dẫn. — **[Nguồn: Lecture 12 – Mục 12.3 / Slide 60]**
- **Câu 35 — Đáp án: D** *(Độ khó: Trung bình)* — Theo quy ước logic của mạch cảm biến IR + Schmitt đảo + PNP ($S=1$ đen $\to$ động cơ tắt, $S=0$ trắng $\to$ động cơ chạy), khi $(S_L, S_R) = (1, 0)$ thì cảm biến trái đang đè vạch đen nên động cơ trái tắt ($M_L=0$) trong khi động cơ phải vẫn chạy ($M_R=1$), làm robot xoay trái bám lại vạch. Ngược lại $(0,1)$ rẽ phải, $(0,0)$ đi thẳng và $(1,1)$ dừng. — **[Nguồn: Lecture 14 – Mục 14.5 / Slide 57, 60]**
- **Câu 36 — Đáp án: B** *(Độ khó: Dễ)* — Thứ tự đúng: biến đổi Laplace hai vế, đặt điều kiện đầu bằng 0, gom mọi số hạng chứa $Y(s)$ và $U(s)$ về hai vế rồi lập tỉ số; lập tỉ số trước khi biến đổi Laplace hoặc khi chưa khử điều kiện đầu đều sai trình tự quy trình. — **[Nguồn: Lecture 8 – Mục 8.2 / Slide 9]**
- **Câu 37 — Đáp án: D** *(Độ khó: Trung bình)* — Bộ điều khiển có trễ bật $u=1$ khi $y < y_L$, tắt $u=0$ khi $y > y_H$, và bên trong vùng $[y_L, y_H]$ phải giữ nguyên trạng thái $u$ trước đó (tính có nhớ). Khi tăng độ rộng $W = 2\delta$, thời gian mỗi chu kỳ $T$ tăng lên nên số lần đóng cắt giảm và relay bền hơn (mỗi chu kỳ gồm $2$ lần thao tác tiếp điểm), đổi lại biên độ dao động quanh giá trị đặt lớn hơn. Các phương án nhiễu phá vỡ tính nhớ hoặc đảo ngược chiều đánh đổi. — **[Nguồn: Lecture 14 – Mục 14.2 / Slide 16, 18–19]**
- **Câu 38 — Đáp án: C** *(Độ khó: Khó)* — Giám sát quá thời gian phát hiện kẹt cơ khí hoặc hỏng cảm biến ở bước event-driven; công tắc hành trình giới hạn ngăn cơ cấu đâm vào cữ cơ khí còn khóa chéo phần mềm là lớp bảo vệ bổ sung độc lập bên cạnh, chứ không thay thế khóa chéo phần cứng NC. — **[Nguồn: Lecture 6 – Mục 6 / Slide 35–36]**
- **Câu 39 — Đáp án: C** *(Độ khó: Dễ)* — Ổn định là thuộc tính của đáp ứng tự nhiên: nó tắt về 0, bị chặn hay phân kỳ hoàn toàn do vị trí các cực của PT đặc trưng; đáp ứng cưỡng bức chỉ quyết định dạng xác lập theo tín hiệu vào. — **[Nguồn: Lecture 9 – Mục 9.1 / Slide 4–6]**
- **Câu 40 — Đáp án: A** *(Độ khó: Dễ)* — Resolution ≠ accuracy; sai số hệ thống (offset, gain, drift) gây lệch trung bình cố định, xử lý bằng hiệu chuẩn; sai số ngẫu nhiên (nhiễu, lượng tử hóa) gây rung phân tán, giảm bằng lọc hoặc lấy trung bình nhiều mẫu. — **[Nguồn: Lecture 12 – Mục 12.3 / Slide 61–64]**
- **Câu 41 — Đáp án: A** *(Độ khó: Trung bình)* — Tắt dần tới hạn ($\zeta = 1$) là biên giới lý tưởng cho đáp ứng nhanh nhất mà không hề dao động hay vọt lố. Khi $0 < \zeta < 1$ hệ có vọt lố và dao động tắt dần; khi $\zeta > 1$ hệ không vọt lố nhưng chậm hơn so với $\zeta = 1$; còn $\zeta = 0$ dao động mãi không tắt. — **[Nguồn: Lecture 4 – Mục 2 / Slide 15]**
- **Câu 42 — Đáp án: D** *(Độ khó: Trung bình)* — Khâu P không có ký ức quá khứ; muốn ngõ ra duy trì giá trị khác 0 với đối tượng thực thì cần tín hiệu điều khiển liên tục khác 0, mà $e=u/K_p$ nên sai số không thể bằng 0; tăng $K_p$ giảm $e_{ss}$ nhưng quá cao sẽ vọt lố, mất ổn định. — **[Nguồn: Lecture 5 – Mục 2–3 / Slide 10–11, 20]**
- **Câu 43 — Đáp án: B** *(Độ khó: Trung bình)* — Quy tắc chọn cực không trội yêu cầu $|\operatorname{Re}(\text{non-dominant})| \ge 4$ đến $5 \times |\operatorname{Re}(\text{dominant})|$ để mode tương ứng tắt rất nhanh, giữ nguyên dáng điệu xấp xỉ bậc hai. Đặt gần quá (ví dụ $2\times$) làm tăng vọt lố và kéo sai lệch đáp ứng; đặt tại gốc hoặc nửa phải gây mất ổn định hoặc làm hỏng đặc tính quá độ. — **[Nguồn: Lecture 10 – Mục 4 / Slide 33]**
- **Câu 44 — Đáp án: C** *(Độ khó: Trung bình)* — IVT dùng giới hạn $s\to\infty$ của $sF(s)$ để lấy $f(0^+)$ không cần Laplace ngược; phát biểu dùng giới hạn $s\to 0$ là của Định lý Giá trị cuối FVT, dễ bị lẫn với IVT. — **[Nguồn: Lecture 7 – Mục 7.3 / Slide 20]**
- **Câu 45 — Đáp án: A** *(Độ khó: Trung bình)* — Encoder hoặc biến trở quay đo vị trí/tốc độ; Load cell/FSR đo lực; NTC/RTD/Thermocouple đo nhiệt độ; Gyroscope/Accelerometer đo gia tốc và chuyển động quay; Pressure transmitter/Flowmeter đo áp suất và lưu lượng. Các phương án nhiễu tráo đổi chéo giữa các nhóm cảm biến. — **[Nguồn: Lecture 3 – Mục 3.3 / Slide 18–22]**
- **Câu 46 — Đáp án: A** *(Độ khó: Dễ)* — Hàm truyền $G(s)=Y(s)/U(s)$ là tỷ số giữa ảnh Laplace của tín hiệu ra $Y(s)$ và tín hiệu vào $U(s)$ khi giả thiết mọi điều kiện đầu bằng không. Các phương án nhiễu đảo ngược tỷ số, bỏ điều kiện đầu bằng không, nhầm về miền thời gian hoặc đánh đồng với tín hiệu sai lệch. — **[Nguồn: Lecture 8 – Mục 8.1 / Slide 4]**
- **Câu 47 — Đáp án: B** *(Độ khó: Dễ)* — $G(s)$ mô tả đầy đủ cả quá độ lẫn xác lập, còn $G(j\omega)$ chỉ là giá trị của $G(s)$ dọc trục ảo $s=j\omega$ nên chỉ phản ánh đáp ứng xác lập hình sin với điều kiện hệ ổn định. — **[Nguồn: Lecture 11 – Mục 11.2 / Slide 9–10]**
- **Câu 48 — Đáp án: A** *(Độ khó: Trung bình)* — Vòng kín đo ngõ ra và dùng sai số để tự sửa, nhờ đó kháng nhiễu tốt; đơn giản, rẻ và phụ thuộc hiệu chuẩn trước là đặc điểm của vòng hở nên dễ bị dùng làm bẫy nhiễu. — **[Nguồn: Lecture 2 – Mục 2.2–2.3 / Slide 12–13, 18]**
- **Câu 49 — Đáp án: B** *(Độ khó: Dễ)* — Hệ khí nén ($6\text{–}10\text{ bar}$) sạch, rẻ, phản ứng nhanh nhưng không khí nén được nên lực vừa phải và khó giữ chính xác vị trí trung gian khi tải đổi; hệ thủy lực ($100\text{–}300\text{ bar}$) dùng dầu gần như không nén được nên cho lực $F = pA$ rất lớn và độ cứng vững cao theo nguyên lý Pascal. Các phương án nhiễu đảo ngược đặc tính vật lý giữa khí nén và thủy lực hoặc bỏ qua nguyên lý Pascal để nhầm sang tổn hao nhiệt $I^2R$. — **[Nguồn: Lecture 13 – Mục 13.2 / Slide 33, 37]**
- **Câu 50 — Đáp án: B** *(Độ khó: Dễ)* — Bốn trụ cột của học phần là cấu trúc, thành phần, nguyên lý hoạt động và kết nối; chi phí sản xuất không nằm trong định hướng nội dung này — bẫy nhiễu nằm ở chỗ chi phí luôn là tiêu chí kỹ thuật nhưng không phải trụ cột học phần. — **[Nguồn: Lecture 1 – Mục 1.1 / Slide 8]**
- **Câu 51 — Đáp án: C** *(Độ khó: Trung bình)* — Virtual short $V_+=V_-$ và $i_+=i_-=0$ của op-amp lý tưởng; follower có $R_{in}$ rất lớn, $R_{out}$ rất nhỏ nên triệt tiêu hiệu ứng tải ($R_2\parallel R_L$ gây sụt áp cầu phân áp); op-amp thực giữ $\text{GBW}=G\cdot f_{-3\text{dB}}$ không đổi nên độ lợi cao thu hẹp băng thông. — **[Nguồn: Lecture 12 – Mục 12.4 / Slide 79–80, 88, 95]**
- **Câu 52 — Đáp án: B** *(Độ khó: Khó)* — Vùng chết (dead zone) do ma sát tĩnh: lệnh nhỏ không làm ngõ ra nhúc nhích, bù bằng offset hoặc khâu I; bão hòa (saturation) khiến vòng kín tạm thời thành vòng hở và gây windup; độ rơ (backlash) bánh răng gây trễ khi đảo chiều, encoder gắn trên trục động cơ không phát hiện được độ rơ ở trục tải. — **[Nguồn: Lecture 13 – Mục 13.3 / Slide 46–48]**
- **Câu 53 — Đáp án: D** *(Độ khó: Trung bình)* — Cảm biến thụ động (RTD, strain gauge, LVDT) thay đổi thông số điện nên cần nguồn kích thích bên ngoài để tạo điện áp/dòng điện đo được; cảm biến chủ động (thermocouple, piezo, photodiode) tự phát năng lượng tín hiệu từ đại lượng đo. Các phương án nhiễu đảo ngược định nghĩa hoặc phân loại sai theo chuẩn ngõ ra/đại lượng đo. — **[Nguồn: Lecture 12 – Mục 12.1 / Slide 8]**
- **Câu 54 — Đáp án: B** *(Độ khó: Trung bình)* — Cực đơn trên trục ảo tạo dao động điều hòa duy trì có biên độ bị chặn (ổn định biên), trong khi cực bội trên trục ảo xuất hiện nhân tử $t^k$ làm đáp ứng tăng không giới hạn (không ổn định). Các phương án nhiễu đảo ngược vai trò cực đơn–cực bội, bỏ qua nguy cơ mất ổn định do cực bội, hoặc nhầm lẫn sang điểm không. — **[Nguồn: Lecture 9 – Mục 9.3 / Slide 14]**
- **Câu 55 — Đáp án: A** *(Độ khó: Dễ)* — Bốn đánh đổi của hồi tiếp là cần cảm biến/dây dẫn, nguy cơ mất ổn định, tăng độ phức tạp và hiệu năng bị giới hạn bởi nhiễu, độ trễ; không lợi ích nào khử sạch hoàn toàn nhiễu nên phương án này là khẳng định sai bản chất. — **[Nguồn: Lecture 5 – Mục 1 / Slide 6]**
- **Câu 56 — Đáp án: D** *(Độ khó: Trung bình)* — Thiết bị chạy theo thời gian cài sẵn (lò vi sóng, đèn giao thông, chiết rót định thời, máy giặt định thời) không đo ngõ ra nên là vòng hở; còn hệ giữ tốc độ xe (80 km/h), điều hòa (25°C), bồn nước có cảm biến mức (70%) và bơm tăng áp (4 bar) dùng phản hồi nên là vòng kín. — **[Nguồn: Lecture 2 – Mục 2.8 / Slide 49]**
- **Câu 57 — Đáp án: C** *(Độ khó: Dễ)* — Để mô hình hóa động lực học hệ thống cơ, điện, nhiệt và chất lỏng trong kỹ thuật điều khiển, bốn công cụ nền tảng là định luật Newton, định luật Kirchhoff, cân bằng năng lượng và cân bằng khối lượng. Các phương án nhiễu chứa những định luật quang học, thiên văn hoặc điện từ không thuộc bộ bốn nền tảng chuẩn này. — **[Nguồn: Lecture 4 – Mục 2 / Slide 10]**
- **Câu 58 — Đáp án: B** *(Độ khó: Khó)* — `bodeplot(sys)` và `margin(sys)` đo GM/PM trên chính hàm truyền đưa vào nên phải là vòng hở; `bandwidth(sys_cl)` định nghĩa băng thông của đáp ứng kín nên bắt buộc truyền `feedback(sys,1)`; các đa thức mẫu số nhân với nhau bằng `conv()` lồng nhau. — **[Nguồn: Lecture 11 – Mục 11.6 / Slide 53, 58–59]**
- **Câu 59 — Đáp án: A** *(Độ khó: Trung bình)* — Từ $V = IR + k_e\omega$ (xác lập) và $T = k_t I$, ta có $\omega = \omega_0(1 - T/T_{\text{stall}})$ với $\omega_0 = V/k_e$ và $T_{\text{stall}} = k_t V/R$. Khi tải tăng, tốc độ giảm nên sức phản điện động $k_e\omega$ giảm, làm dòng phần ứng và mô-men tăng tuyến tính đến $T_{\text{stall}}$ tại $\omega = 0$. Ở trạng thái kẹt trục, công suất cơ $P_{\text{out}} = T\omega = 0$ nên hiệu suất bằng $0\%$ (toàn bộ năng lượng tỏa nhiệt trên $R$). — **[Nguồn: Lecture 13 – Mục 13.2 / Slide 17]**
- **Câu 60 — Đáp án: C** *(Độ khó: Trung bình)* — Thay $s\to s+a$ tương ứng nhân hàm thời gian với $e^{-at}$ (dịch tần số), kéo toàn bộ cực dịch trái $a$; riêng phép nhân $e^{-as}$ mới là dịch thời gian tạo trễ thuần. — **[Nguồn: Lecture 7 – Mục 7.3 / Slide 18–19]**
- **Câu 61 — Đáp án: D** *(Độ khó: Khó)* — Khi dời khối $G(s)$ tiến ra sau điểm rẽ nhánh (pickoff point), nhánh rẽ mất $G(s)$ đi qua nó nên phải nhân bản thêm $G(s)$ trên nhánh rẽ để giữ nguyên tín hiệu. Các quy tắc đúng khác là: tiến qua bộ cộng thêm $1/G(s)$ nhánh kia, lùi qua bộ cộng thêm $G(s)$ nhánh kia, và lùi qua điểm rẽ thêm $1/G(s)$ vào nhánh còn lại không chứa $G(s)$ ban đầu. — **[Nguồn: Lecture 2 – Mục 2.6 / Slide 34]**
- **Câu 62 — Đáp án: B** *(Độ khó: Khó)* — Giới hạn dưới $f_c \ge 5f_{\text{loop}}$ giúp bộ lọc không làm méo hay trễ pha quá mức tín hiệu điều khiển hữu ích; giới hạn trên $f_c \le f_s/2$ giúp suy giảm mạnh nhiễu tần số cao hơn tần số Nyquist $f_N = f_s/2$ trước khi lấy mẫu. Một khi đã xảy ra chồng phổ (aliasing) tại $f_a = |f - nf_s|$, thông tin tần số bị trộn lẫn không thể tách bằng lọc số phía sau. Bộ lọc RC bậc một có độ dốc $-20\text{ dB/dec}$ (lệch pha $-45^\circ$ tại $f_c$) và không triệt tiêu sai số lượng tử hóa ADC. — **[Nguồn: Lecture 12 – Mục 12.5 / Slide 104]**
- **Câu 63 — Đáp án: A** *(Độ khó: Dễ)* — Thành tố P tỷ lệ với sai lệch hiện tại $e(t)$, thành tố I cộng dồn sai lệch trong quá khứ $\int e(\tau)d\tau$, còn thành tố D dựa trên tốc độ biến thiên $de(t)/dt$. Các phương án nhiễu tráo đổi thứ tự tương ứng giữa P, I và D. — **[Nguồn: Lecture 5 – Mục 5.2 / Slide 9]**
- **Câu 64 — Đáp án: D** *(Độ khó: Trung bình)* — Time-driven chuyển bước khi timer hết khoảng định sẵn, trong khi event-driven chuyển bước khi cảm biến báo điều kiện quy trình đạt được; các hệ thực tế thường kết hợp cả hai bằng cơ chế giám sát quá thời gian (timeout) để phát hiện kẹt hay hỏng cảm biến. Các phương án nhiễu tráo định nghĩa hoặc phủ nhận vai trò của timeout. — **[Nguồn: Lecture 6 – Mục 6.1 / Slide 6]**
- **Câu 65 — Đáp án: C** *(Độ khó: Khó)* — Quy tắc phân biệt cốt lõi là: 'Disturbance affects the process. Noise affects what we know about the process.' Nhiễu tải (gió, độ dốc, mô-men tải, mở cửa, nhu cầu nước đổi) tác động vào Plant; còn nhiễu đo (EMI, rung động, nhiệt độ, truyền dẫn/dây dẫn) tác động vào Sensor. Các phương án nhiễu tráo đổi nguồn gốc hoặc vị trí tác động. — **[Nguồn: Lecture 3 – Mục 3.6 / Slide 34]**
- **Câu 66 — Đáp án: D** *(Độ khó: Trung bình)* — `pole/zero/pzmap` tìm và vẽ cực–không, `stepinfo` trích thông số quá độ, `impulse/step` vẽ đáp ứng, `series/feedback` ghép khối; root locus là bài của `rlocus`, không phải `pole`, nên phát biểu ghép ngược là bẫy. — **[Nguồn: Lecture 8 – Mục 8.6 / Slide 40–43, 49]**
- **Câu 67 — Đáp án: B** *(Độ khó: Dễ)* — Bỏ qua điện cảm nhỏ, cặp phương trình điện – cơ của động cơ DC rút gọn thành phương trình vi phân bậc nhất $\tau\dot{\omega}+\omega=Ku$ với đầu vào là điện áp và ngõ ra là tốc độ góc. — **[Nguồn: Lecture 4 – Mục 1 / Slide 3–4]**
- **Câu 68 — Đáp án: D** *(Độ khó: Khó)* — Hàng toàn số $0$ xảy ra khi phương trình đặc trưng có các nghiệm đối xứng qua gốc tọa độ (thường là cặp cực $\pm j\omega$ trên trục ảo hoặc cặp nghiệm thực $\pm\sigma$, hoặc bộ bốn đối xứng), và chính $A(s)$ là nhân tử chứa các nghiệm đối xứng đó. Các phương án nhiễu nhầm sang cực thực âm ổn định, điểm không ẩn, hoặc cực trội quá tắt dần. — **[Nguồn: Lecture 9 – Mục 9.5 / Slide 37]**
- **Câu 69 — Đáp án: D** *(Độ khó: Dễ)* — Thứ tự đúng: viết PT đặc trưng vòng kín chứa $K_p, K_i, K_d$ → đồng nhất từng lũy thừa $s$ với $D^*(s)=(s-s_1)\cdots(s-s_k)$ → giải hệ phương trình tuyến tính tìm thông số điều khiển. — **[Nguồn: Lecture 10 – Mục 4 / Slide 26–27]**
- **Câu 70 — Đáp án: A** *(Độ khó: Dễ)* — Ưu điểm lớn nhất của miền tần số là đo trực tiếp trên hệ thật bằng quét sin (sine-sweep) không cần mô hình toán chính xác, đồng thời đánh giá ổn định tương đối và đặc tính lọc, cộng hưởng mà không phải giải cực vòng kín. — **[Nguồn: Lecture 11 – Mục 11.1 / Slide 5–6]**
- **Câu 71 — Đáp án: D** *(Độ khó: Khó)* — Nền trắng phản xạ hồng ngoại mạnh cho $V$ cao, vạch đen cho $V$ thấp; qua Schmitt trigger đảo, vạch đen ra mức HIGH, nền trắng mức LOW; transistor PNP dẫn khi cực B mức LOW nên nền trắng bật động cơ, vạch đen tắt động cơ — không cần cổng đảo rời. — **[Nguồn: Lecture 14 – Mục 14.5 / Slide 53–55, 58–60]**
- **Câu 72 — Đáp án: D** *(Độ khó: Trung bình)* — Relay cơ: điện trở tiếp điểm thấp ($P=I^2R$) nhưng ồn, chậm, mòn cơ khí; SSR: sụt áp thuận $\approx 1.2\text{ V}$ ($P=V_{on}I$, cần tản nhiệt) nhưng đóng cắt nhanh, êm, tuổi thọ dài; tải đóng cắt tần suất cao chọn SSR, tải dòng lớn ít đóng cắt chọn relay/contactor. — **[Nguồn: Lecture 13 – Mục 13.2 / Slide 28, 30–31]**
- **Câu 73 — Đáp án: B** *(Độ khó: Dễ)* — Logic tổ hợp không có nhớ (đầu ra chỉ xác định bởi đầu vào hiện tại), còn logic tuần tự có nhớ (đầu ra và bước kế tiếp phụ thuộc cả đầu vào hiện tại lẫn trạng thái hiện hành). Các đáp án nhiễu đảo ngược tính có nhớ hoặc gán sai loại tín hiệu và cơ cấu chấp hành. — **[Nguồn: Lecture 6 – Mục 6.1 / Slide 8]**
- **Câu 74 — Đáp án: A** *(Độ khó: Trung bình)* — Cực thực dương cho thành phần $e^{|\sigma|t}$ tăng hàm mũ không giới hạn, hệ mất ổn định; cực thực âm mới cho suy giảm mũ, còn cặp cực phức ở nửa phải mới tạo dao động biên độ tăng dần. — **[Nguồn: Lecture 8 – Mục 8.5 / Slide 24–25, 29–30]**
- **Câu 75 — Đáp án: B** *(Độ khó: Trung bình)* — Khâu tích phân (I) tiếp tục tích lũy khi còn sai lệch nên triệt tiêu được sai lệch xác lập $e_{ss}$, nhưng mặt trái là làm đáp ứng chậm hơn, tăng độ vọt lố và có nguy cơ bão hòa tích phân (integral windup). Các phương án nhiễu nhầm sang đặc tính của khâu D hoặc P, hoặc nêu sai hệ quả về $e_{ss}$. — **[Nguồn: Lecture 5 – Mục 5.2 / Slide 12]**
- **Câu 76 — Đáp án: C** *(Độ khó: Trung bình)* — `roots(den)` trả vector nghiệm, `real(...)<0` kiểm tra từng phần thực nằm trong LHP mở và `all` gom lại thành một phép thử logic đủ dùng trong vòng lặp `for` quét miền $K$; các biểu thức còn lại kiểm tra nhầm phần ảo hoặc độ lớn. — **[Nguồn: Lecture 9 – Mục 9.7 / Slide 46–47]**
- **Câu 77 — Đáp án: B** *(Độ khó: Khó)* — Từ $\tau\dot{y} + y = Ku$, suy ra $\dot{y}(t) = \frac{Ku(t) - y(t)}{\tau}$. Áp dụng xấp xỉ Euler $\dot{y}(k) \approx \frac{y(k+1) - y(k)}{\text{dt}}$ thu được `y(k+1) = y(k) + dt*(K*u - y(k))/tau;`. Các phương án nhiễu nhân thay vì chia `tau`, đảo dấu sai số $(y - Ku)$ hoặc đặt sai giá trị nền $K\cdot u$ thay vì $y(k)$. — **[Nguồn: Lecture 4 – Mục 5 / Slide 33]**
- **Câu 78 — Đáp án: B** *(Độ khó: Trung bình)* — Ở mạch tuyến tính, phần chênh lệch điện áp $(V_s - V_m)$ rơi trực tiếp trên transistor đang mang dòng $I$ nên sinh nhiệt lớn $P_T = (V_s - V_m)I$. Ở mạch chuyển mạch PWM, transistor luân phiên giữa ngắt ($I \approx 0$) và dẫn bão hòa ($V \approx 0$, chỉ còn tổn hao dẫn nhỏ $P_T = DI^2 R_{\text{on}}$), do đó hiệu suất cao hơn rất nhiều. Các phương án nhiễu nhầm lẫn công thức tổn hao tuyến tính với chuyển mạch và mô tả sai trạng thái hoạt động của khóa. — **[Nguồn: Lecture 13 – Mục 13.4 / Slide 57–58]**
- **Câu 79 — Đáp án: C** *(Độ khó: Trung bình)* — Để phép đo không làm xấu đặc tính động của vòng lặp điều khiển kín, băng thông cảm biến ($f_b = \frac{1}{2\pi\tau}$) phải cao hơn tần số làm việc vòng lặp $5\text{–}10$ lần, nhờ đó độ trễ pha và suy hao biên độ tại $f_{\text{loop}}$ là rất nhỏ. Các phương án nhiễu nhầm sang sai số lượng tử ADC, đảo ngược công thức chuẩn $t_r \approx 2.2\tau$ và $t_s \approx 4\tau$, hoặc nhầm định nghĩa tần số cắt $-3\text{ dB}$. — **[Nguồn: Lecture 12 – Mục 12.3 / Slide 70]**
- **Câu 80 — Đáp án: C** *(Độ khó: Dễ)* — Chu trình hoạt động nền tảng gồm bốn bước tuần tự: đo lường giá trị hiện tại, so sánh với giá trị mong muốn, quyết định luật điều khiển, và tác động lên hệ thống (Measure → Compare → Decide → Act). Các phương án khác đảo lộn quan hệ nhân quả vì không thể so sánh hay quyết định trước khi đo. — **[Nguồn: Lecture 1 – Mục 1.1 / Slide 3]**
- **Câu 81 — Đáp án: A** *(Độ khó: Trung bình)* — Không có trễ tác động, nhiệt độ lò dao động hàm mũ đúng giữa $y_L$ và $y_H$ (biên độ đỉnh–đỉnh là $W$, lệch $\pm W/2$). Khi có thêm trễ tác động $t_d$, sau khi vượt ngưỡng lò vẫn tiếp tục gia nhiệt/nguội thêm một khoảng $\Delta T$ (cỡ $\frac{T_\infty - y_H}{\tau}t_d$), nên dao động đỉnh–đỉnh mở rộng lên $W + 2\Delta T$. Thời gian trễ không làm giảm dao động hay thay đổi $K = R_{\text{th}}P$. — **[Nguồn: Lecture 14 – Mục 14.4 / Slide 42]**
- **Câu 82 — Đáp án: C** *(Độ khó: Dễ)* — PLC kết hợp biến tần (VFD/Inverter) để điều khiển động cơ AC là cấu hình chuẩn công nghiệp. Các phương án nhiễu ghép sai cặp chuẩn: MCU thường đi với H-Bridge cho động cơ DC; PLC dùng SSR cho điện trở nhiệt, dùng Relay cho van điện từ và xy-lanh; Motion Controller dùng Servo Drive cho động cơ Servo. — **[Nguồn: Lecture 3 – Mục 3.1 / Slide 6]**
- **Câu 83 — Đáp án: A** *(Độ khó: Khó)* — Với hàm phân thức hữu tỷ hợp thức chặt (bậc tử nhỏ hơn bậc mẫu), PFE yêu cầu phân tích mẫu thành nhân tử, tách thành tổng $\frac{A}{s-p_1}+\frac{B}{s-p_2}+\dots$ rồi giải hệ số và tra từng số hạng theo bảng chuẩn; các phương án nhiễu dùng sai bước thế nghiệm tử số, chuyển sang biến đổi Fourier hoặc áp dụng L'Hôpital không đúng bản chất. — **[Nguồn: Lecture 7 – Mục 7.4 / Slide 31]**
- **Câu 84 — Đáp án: D** *(Độ khó: Trung bình)* — Sơ đồ khối chỉ mô tả chức năng của từng khối, dòng tín hiệu có hướng và điểm cộng/trừ đại số, không thể hiện dây nối vật lý hay kích thước hình học; sơ đồ khối dùng được cho cả hệ liên tục và rời rạc. — **[Nguồn: Lecture 2 – Mục 2.5 / Slide 25–27]**
- **Câu 85 — Đáp án: B** *(Độ khó: Trung bình)* — Mỗi tần số gãy đơn tạo đúng 2 mốc đổi độ dốc pha tại $\omega_i/10$ (bắt đầu cộng dốc $\pm 45^\circ/\text{dec}$) và $10\omega_i$ (trừ ngược về phẳng); trong từng đoạn, pha nội suy tuyến tính theo $\log_{10}(\omega_{\text{end}}/\omega_{\text{start}})$. — **[Nguồn: Lecture 11 – Mục 11.3 / Slide 36]**
- **Câu 86 — Đáp án: A** *(Độ khó: Trung bình)* — Trên mặt phẳng $s$: $POT$ ràng buộc $\zeta \ge \zeta_{\min}$ (góc $|\theta| \le \arccos(\zeta_{\min})$ so với trục thực âm); $t_r \approx 1.8/\omega_n$ ràng buộc ngoài vòng tròn $|s| = \omega_n \ge 1.8/t_{r,\max}$; $t_s(2\%) = 4/(\zeta\omega_n)$ ràng buộc bên trái đường thẳng đứng $\operatorname{Re}(s) \le -4/t_{s,\max}$. Các phương án nhiễu hoán đổi hình học hoặc đảo chiều bất đẳng thức. — **[Nguồn: Lecture 10 – Mục 3 / Slide 13–16]**
- **Câu 87 — Đáp án: D** *(Độ khó: Dễ)* — $\sin(\omega t)$ có biến đổi là $\omega/(s^2+\omega^2)$, còn $s/(s^2+\omega^2)$ là của $\cos(\omega t)$ — tử là $s$ hay $\omega$ dễ bị hoán đổi khi nhớ máy; ba cặp còn lại đều đúng theo bảng chuẩn. — **[Nguồn: Lecture 7 – Mục 7.2 / Slide 9–14]**
- **Câu 88 — Đáp án: B** *(Độ khó: Trung bình)* — HMI chỉ là lớp giao diện cấp tín hiệu đầu vào (Start/Stop/Reset, báo bước, E-stop ghi đè mọi trạng thái) và hiển thị, không bao giờ tự quyết định trình tự; mỗi cơ cấu chấp hành do 1 bit ngõ ra của bước đang kích hoạt điều khiển. — **[Nguồn: Lecture 6 – Mục 2 / Slide 12, 14]**
- **Câu 89 — Đáp án: C** *(Độ khó: Dễ)* — Hệ truyền động tách rõ đường tín hiệu điều khiển (công suất nhỏ) khỏi đường công suất; hộp truyền động khớp tốc độ/mô-men; tổn hao theo $\eta=P_{out}/P_{in}$ biến thành nhiệt; chọn cơ cấu chấp hành nên cộng hệ số dự phòng 30–50%. — **[Nguồn: Lecture 13 – Mục 13.1 / Slide 6, 9, 11]**
- **Câu 90 — Đáp án: D** *(Độ khó: Khó)* — Hàm truyền được gọi là hợp thức (proper) và khả thi vật lý (realizable) khi $m\le n$; riêng trường hợp $m<n$ là hợp thức chặt (strictly proper). Ngược lại, khi $m>n$, hàm truyền không hợp thức (improper) vì đòi hỏi khâu vi phân lý tưởng khuếch đại vô hạn ở tần số cao nên không khả thi vật lý. — **[Nguồn: Lecture 8 – Mục 8.2 / Slide 14]**
- **Câu 91 — Đáp án: A** *(Độ khó: Trung bình)* — `hold on` giữ trục đồ thị hiện hành để vẽ chồng đường mới; các lệnh còn lại đều thật nhưng đảm nhiệm chức năng khác (tạo vector, chú thích, lưới) nên dễ gây nhầm khi đọc nhanh. — **[Nguồn: Lecture 1 – Mục 1.5 / Slide 32–34]**
- **Câu 92 — Đáp án: C** *(Độ khó: Dễ)* — Với lò nhiệt, biến thao tác là công suất gia nhiệt còn biến điều khiển là nhiệt độ đạt được; cặp này bị đảo ngược vai trò nên ghép sai, các cặp còn lại đều đúng thứ tự thao tác dẫn đến điều khiển. — **[Nguồn: Lecture 3 – Mục 3.2 / Slide 8]**
- **Câu 93 — Đáp án: C** *(Độ khó: Dễ)* — Hồi tiếp lấy thông tin từ ngõ ra và dẫn ngược để quyết định hành động điều khiển; việc tăng công suất tín hiệu là chức năng của mạch giao tiếp công suất, không phải bản chất hồi tiếp. — **[Nguồn: Lecture 2 – Mục 2.3 / Slide 15–16]**
- **Câu 94 — Đáp án: A** *(Độ khó: Khó)* — Tăng bước `dt` làm sai số xấp xỉ Euler lớn hơn; thay đổi $K$ chỉ đổi biên độ xác lập còn thay đổi $\tau$ mới làm đổi tốc độ hội tụ của đáp ứng theo mốc $4\text{–}5\tau$. — **[Nguồn: Lecture 4 – Mục 5 / Slide 33–35]**
- **Câu 95 — Đáp án: C** *(Độ khó: Dễ)* — Phân vùng chuẩn theo $\zeta$ của hệ bậc hai: $\zeta = 0$ chưa tắt dần (undamped, cặp cực thuần ảo), $0 < \zeta < 1$ tắt dần dưới tới hạn (underdamped), $\zeta = 1$ tắt dần tới hạn (critically damped, cực kép thực âm), và $\zeta > 1$ quá tới hạn (overdamped). Ba phương án còn lại tráo đổi tên gọi hoặc suy diễn sai sang mất ổn định. — **[Nguồn: Lecture 9 – Mục 9.4 / Slide 21]**
- **Câu 96 — Đáp án: A** *(Độ khó: Dễ)* — Với chuẩn dòng điện $4\text{–}20\text{ mA}$, dòng $4\text{ mA}$ biểu diễn giá trị $0\%$ nên trạng thái $0\text{ mA}$ được nhận biết ngay là đứt dây hoặc mất nguồn; đồng thời vòng dòng ít bị ảnh hưởng bởi sụt áp đường dây và nhiễu điện từ hơn tín hiệu áp $0\text{–}10\text{ V}$. Các phương án nhiễu nhầm sang tốc độ lấy mẫu ADC (không phụ thuộc chuẩn truyền dòng/áp), khả năng cấp công suất cho động cơ (chỉ là tín hiệu đo), hoặc tự tuyến tính hóa cảm biến. — **[Nguồn: Lecture 12 – Mục 12.1 / Slide 13]**
- **Câu 97 — Đáp án: B** *(Độ khó: Trung bình)* — Quy tắc Ziegler–Nichols là công thức thực nghiệm tạo điểm khởi đầu (đáp ứng thường có độ vọt lố 20–40% nên cần tinh chỉnh thêm); phương pháp 1 (vòng hở) dựa vào độ dốc $R$ và độ trễ $L$, còn phương pháp 2 (vòng kín) dựa vào độ lợi tới hạn $K_u$ và chu kỳ dao động $P_u$. Các đáp án nhiễu tráo đổi cặp thông số, hiểu sai về mức độ tối ưu hoặc nhầm ký hiệu. — **[Nguồn: Lecture 5 – Mục 5.5 / Slide 31–35, 37]**
- **Câu 98 — Đáp án: C** *(Độ khó: Trung bình)* — Cả nhánh gia nhiệt (tiến hàm mũ về $T_a+K$) lẫn nhánh nguội (tiến về $T_a$) đều có cùng hằng số thời gian $\tau=R_{th}C$; sau pha khởi động hệ vào chu trình giới hạn duy trì không tắt, với $W$ nhỏ chu kỳ $T$ xấp xỉ tỷ lệ thuận $W$. — **[Nguồn: Lecture 14 – Mục 14.4 / Slide 36–39, 41]**
- **Câu 99 — Đáp án: A** *(Độ khó: Trung bình)* — Tại $\omega = 1$, hạng $(j\omega)^{m-n}$ có độ lớn $1$ (tức $0$ dB) nên đường ban đầu đi qua $(1, 20\log_{10}|K|)$, và mỗi decade tần số thay đổi $20(m-n)$ dB nên đi qua $(10, 20\log_{10}|K|+20(m-n))$. Ba phương án nhiễu nhầm điểm $\omega=0$ (không tồn tại trên trục log), sai dấu độ dốc $n-m$, hoặc hiểu sai thành bước nhảy đứng. — **[Nguồn: Lecture 11 – Mục 11.3 / Slide 25]**
- **Câu 100 — Đáp án: D** *(Độ khó: Dễ)* — Giữ $\zeta$ và tăng $\omega_n$ đẩy cặp cực dịch xa gốc tọa độ dọc theo tia góc $\theta$ không đổi, làm $|\sigma|=\zeta\omega_n$ tăng nên rút ngắn $t_s, t_r$, nhưng đổi lại đòi hỏi nỗ lực điều khiển và băng thông lớn hơn. — **[Nguồn: Lecture 10 – Mục 1 / Slide 4–5]**
- **Câu 101 — Đáp án: D** *(Độ khó: Trung bình)* — Khâu tích phân/vi phân thuần không có tần số gãy hữu hạn: biên độ là đường thẳng dốc $\pm 20N\text{ dB/dec}$ luôn cắt mức $0\text{ dB}$ tại $\omega=1\text{ rad/s}$, pha phẳng không đổi tại $\pm 90^\circ N$. — **[Nguồn: Lecture 11 – Mục 11.3 / Slide 16, 21, 33]**
- **Câu 102 — Đáp án: A** *(Độ khó: Dễ)* — Shunt cho $V_{sh}=IR_{sh}$ đơn giản nhưng sinh tổn hao $I^2R_{sh}$ và không cách ly galvanic với mạch lực; Hall (như ACS712 nguồn 5 V) cách ly điện hoàn toàn, không tổn hao nối tiếp, đặt điểm 0 A tại 2.5 V để đo được dòng hai chiều. — **[Nguồn: Lecture 12 – Mục 12.2 / Slide 50–52]**
- **Câu 103 — Đáp án: A** *(Độ khó: Trung bình)* — Khi ngắt đột ngột dòng điện qua cuộn cảm, biểu thức $v = L\frac{di}{dt}$ sinh điện áp cảm ứng ngược rất lớn có thể đánh thủng transistor. Diode dập xung ngược mắc song song ngược với tải cảm sẽ phân cực thuận ngay khi khóa ngắt, tạo vòng kín cho dòng điện cảm suy giảm từ từ và kẹp điện áp trên khóa quanh $V_s + V_D$ (tổn hao diode $P_D = V_F I(1-D)$). Diode không có nhiệm vụ san phẳng PWM hay chặn dòng thuận lúc khóa đóng. — **[Nguồn: Lecture 13 – Mục 13.4 / Slide 63, 68]**
- **Câu 104 — Đáp án: A** *(Độ khó: Trung bình)* — Logarit chuyển phép nhân độ lớn thành phép cộng (nguyên lý chồng chất trên Bode), còn hằng số âm $K < 0$ có mô-đun $|K|$ nên biên độ vẫn là $20\log_{10}|K|$ dB nhưng góc pha bị dịch thêm $\pm 180^\circ$. Các phương án nhiễu đổi sai tính chất logarit, đặt dấu trừ trước $20\log_{10}|K|$, hoặc bỏ qua dịch pha $180^\circ$. — **[Nguồn: Lecture 11 – Mục 11.3 / Slide 15, 20, 32]**
- **Câu 105 — Đáp án: B** *(Độ khó: Trung bình)* — Biến đổi Laplace biến tích chập trong miền thời gian thành phép nhân đại số trong miền phức: $\mathcal{L}\{f(t)*g(t)\} = F(s)G(s)$. Nhầm thành phép nhân thông thường $f(t)\cdot g(t)$ là sai lầm kinh điển trong phân tích hệ tuyến tính. — **[Nguồn: Lecture 7 – Mục 7.3 / Slide 22]**
- **Câu 106 — Đáp án: B** *(Độ khó: Dễ)* — Mức chênh lệch công suất (power mismatch) giữa chân điều khiển MCU (cỡ $66\text{ mW}$) và cơ cấu chấp hành (có thể lên tới khoảng $72\text{ W}$ hoặc cao hơn) khiến việc nối trực tiếp làm quá tải, sụt áp và hư hỏng vi điều khiển; do đó cần tầng lái công suất (driver) và nguồn cấp ngoài độc lập. Các phương án nhiễu sai về khả năng phát PWM của MCU, điện áp 3 pha, hoặc nhầm sang điện trở $250\,\Omega$ của vòng dòng cảm biến. — **[Nguồn: Lecture 13 – Mục 13.1 / Slide 5–6]**
- **Câu 107 — Đáp án: C** *(Độ khó: Khó)* — Công thức $POT = e^{-\frac{\zeta\pi}{\sqrt{1-\zeta^2}}} \times 100\%$ chỉ chứa $\zeta$, không phụ thuộc $\omega_n$. Trong khi đó $t_p = \frac{\pi}{\omega_n\sqrt{1-\zeta^2}}$ và $t_s \approx \frac{4}{\zeta\omega_n}$ ($\pm 2\%$) hoặc $\frac{3}{\zeta\omega_n}$ ($\pm 5\%$) đều tỷ lệ nghịch với $\omega_n$. Các phương án nhiễu cho rằng $t_p, t_s$ độc lập/tỷ lệ thuận với $\omega_n$ hoặc đảo ngược hệ số $3$ và $4$ giữa hai tiêu chuẩn xác lập. — **[Nguồn: Lecture 4 – Mục 4 / Slide 26–29]**
- **Câu 108 — Đáp án: D** *(Độ khó: Trung bình)* — Hai kỹ thuật chống bão hòa tích phân chuẩn là kẹp tích phân (clamping / conditional integration — ngưng tích lũy khi đầu ra bão hòa) và tính ngược (back-calculation — phản hồi sai khác bão hòa để xả tích phân). Đạo hàm tín hiệu đo dùng cho derivative kick; tăng $K_i$ làm windup nặng hơn; chuyển vòng hở mất khả năng bù sai lệch. — **[Nguồn: Lecture 5 – Mục 5.6 / Slide 40]**
- **Câu 109 — Đáp án: A** *(Độ khó: Trung bình)* — A, B lệch pha $90^\circ$ cho biết chiều quay (A sớm B một chiều, B sớm A chiều ngược lại), Z tạo mốc 1 xung/vòng; encoder tuyệt đối đọc ngay vị trí khi bật nguồn, không cần homing; SSI chỉ cần 4 dây đi xa thay vì $N+2$ dây song song. — **[Nguồn: Lecture 12 – Mục 12.2 / Slide 18–20, 22]**
- **Câu 110 — Đáp án: C** *(Độ khó: Trung bình)* — Cực nằm gần trục ảo nhất có hằng số thời gian lớn nhất nên suy giảm chậm nhất và chi phối đáp ứng; cặp cực–không sát nhau (ở nửa trái ổn định) có ảnh hưởng gần triệt tiêu nhau. Các phương án nhiễu nhầm cực xa trục ảo là cực trội, nhầm điểm không chi phối cực trội, hoặc cho rằng cực trội luôn trên trục ảo và triệt tiêu áp dụng cho cực không ổn định. — **[Nguồn: Lecture 8 – Mục 8.5 / Slide 34]**
- **Câu 111 — Đáp án: A** *(Độ khó: Dễ)* — Bộ điều khiển chỉ tạo được tín hiệu công suất rất nhỏ nên cần mạch giao tiếp công suất khuếch đại, biến lệnh thành công suất đủ kéo tải; cách ly tín hiệu hay tăng tốc lấy mẫu không phải lý do bản chất. — **[Nguồn: Lecture 3 – Mục 3.1 / Slide 5–7]**
- **Câu 112 — Đáp án: D** *(Độ khó: Trung bình)* — Trong phép đo 4 dây Kelvin cho Pt100, nguồn dòng kích thích đi qua cặp dây ngoài, còn cặp dây trong nối vào đầu đo điện áp trở kháng vào rất cao nên dòng chạy qua dây đo gần bằng $0$, khiến sụt áp trên dây đo triệt tiêu và $R_t = V/I$ chính xác. Các phương án nhiễu nhầm sang mắc song song chia tư điện trở, hiệu ứng cặp nhiệt điện, hoặc coi Pt100 là cảm biến chủ động. — **[Nguồn: Lecture 12 – Mục 12.2 / Slide 32–33]**
- **Câu 113 — Đáp án: C** *(Độ khó: Trung bình)* — Động cơ bước chia mỗi vòng thành các góc bước rời rạc $\theta_s$, vị trí tỉ lệ số xung cấp $N_p$ nên dễ vận hành vòng hở nhưng dễ mất bước nếu quá tải; BLDC không có chổi than cơ khí, chuyển mạch điện tử theo tần số điện $f_e = pn/60$ nên ít mài mòn, êm và hiệu suất cao. Các phương án nhiễu nhầm sang đồng bộ cứng theo lưới $50\text{ Hz}$ hoặc đảo ngược cơ chế cổ góp/chuyển mạch giữa hai loại động cơ. — **[Nguồn: Lecture 13 – Mục 13.2 / Slide 20–23]**
- **Câu 114 — Đáp án: D** *(Độ khó: Dễ)* — Điều khiển Servo (Tracking) buộc ngõ ra bám theo tín hiệu đặt thay đổi (như khớp robot, bàn máy CNC, quỹ đạo bay drone). Ba phương án còn lại đều thuộc bài toán Regulator control (ổn định quanh một điểm làm việc cố định, thường đưa sai số hoặc độ lệch về 0). — **[Nguồn: Lecture 2 – Mục 2.1 / Slide 6]**
- **Câu 115 — Đáp án: C** *(Độ khó: Trung bình)* — Với đầu vào bậc thang đơn vị, hệ Type-0 dùng PD cho sai số $e_{ss} = 1/(1 + K_p G(0)) \neq 0$ nên cần khâu tích phân (PI/PID) để nâng Type và đưa $e_{ss}$ về $0$; đối tượng Type-1 vốn đã có một cực tại gốc nên đạt $e_{ss} = 0$ ngay với P/PD. Các phương án nhiễu đảo ngược hai loại hệ hoặc phóng đại sai vai trò của $K_d$ và $K_i$. — **[Nguồn: Lecture 10 – Mục 4 / Slide 23–25]**
- **Câu 116 — Đáp án: B** *(Độ khó: Dễ)* — Quy trình chỉnh định thủ công chuẩn đặt $K_i=K_d=0$, tăng dần $K_p$ để đạt tốc độ đáp ứng cơ bản, sau đó tăng $K_i$ để loại bỏ sai lệch xác lập, rồi thêm $K_d$ để tăng giảm chấn và lặp lại tinh chỉnh. Các phương án nhiễu sắp sai thứ tự ưu tiên giữa P, I và D. — **[Nguồn: Lecture 5 – Mục 5.4 / Slide 25]**
- **Câu 117 — Đáp án: B** *(Độ khó: Dễ)* — Độ dài vector $|G(j\omega)|=\sqrt{\operatorname{Re}^2+\operatorname{Im}^2}=M(\omega)$ là biên độ, góc $\tan^{-1}(\operatorname{Im}/\operatorname{Re})$ là pha; cho $\omega$ quét dọc trục ảo, đầu mút vector vạch nên quỹ đạo đáp ứng tần số trên mặt phẳng phức. — **[Nguồn: Lecture 11 – Mục 11.2 / Slide 11–12]**
- **Câu 118 — Đáp án: B** *(Độ khó: Trung bình)* — Cảm biến tiệm cận cảm ứng phát hiện vật kim loại không tiếp xúc. Các phương án còn lại mô tả lần lượt cảm biến quang điện (A), công tắc hành trình cơ khí (C) và công tắc phao/mức (D). — **[Nguồn: Lecture 6 – Mục 6.2 / Slide 11]**
- **Câu 119 — Đáp án: A** *(Độ khó: Trung bình)* — $V_{\text{in}}$ vào ngõ đảo, điện áp tham chiếu kết hợp hồi tiếp dương từ $V_{\text{out}}$ về ngõ không đảo tạo ngưỡng phụ thuộc trạng thái ngõ ra: $V_{\text{in}}$ tăng vượt $V_H$ thì ngõ ra xuống thấp, giảm dưới $V_L$ thì ngõ ra lên cao. — **[Nguồn: Lecture 14 – Mục 14.3 / Slide 26–28, 30]**
- **Câu 120 — Đáp án: D** *(Độ khó: Dễ)* — Theo định nghĩa BIBO, hệ ổn định khi với mọi đầu vào bị chặn $|r(t)| \le M$ thì đầu ra luôn bị chặn $|y(t)| \le N$. Các phương án nhiễu ràng buộc sai điều kiện đầu vào giảm về không, thu hẹp sai chỉ xét riêng bậc thang đơn vị, hoặc đánh đồng ổn định BIBO với sai số xác lập bằng không. — **[Nguồn: Lecture 9 – Mục 9.1 / Slide 5]**
- **Câu 121 — Đáp án: B** *(Độ khó: Trung bình)* — Trễ thời gian $a$ giây nhân thêm thừa số $e^{-as}$ trong miền $s$, còn nhân hàm mũ $e^{-at}$ trong miền thời gian dịch biến phức thành $F(s+a)$. Các đáp án nhiễu tráo đổi hai tính chất, sai dấu số mũ/dịch chuyển hoặc thay bằng phép nhân/chia hằng số $a$. — **[Nguồn: Lecture 7 – Mục 7.3 / Slide 18]**
- **Câu 122 — Đáp án: A** *(Độ khó: Trung bình)* — Với $\dot{y}=(Ku-y)/\tau$, khi $y>Ku$ thì $\dot{y}<0$ nên ngõ ra giảm dần về cân bằng $y=Ku$; hệ bậc một không dao động và không tăng khi đã vượt mức cân bằng. — **[Nguồn: Lecture 4 – Mục 2 / Slide 11–12]**
- **Câu 123 — Đáp án: C** *(Độ khó: Trung bình)* — Đạo hàm bậc hai cần đủ cả vị trí đầu và vận tốc đầu: $\mathcal{L}\{f''\}=s^2F(s)-sf(0)-f'(0)$, trong đó thừa số $s$ đi kèm $f(0)$ chứ không phải $f'(0)$; hoán đổi vai trò hai số hạng đầu là bẫy điển hình. — **[Nguồn: Lecture 7 – Mục 7.4 / Slide 25–27]**
- **Câu 124 — Đáp án: B** *(Độ khó: Khó)* — Từ dạng $e^{-\sigma t}\sin(\omega_d t + \varphi)$ với $\tau = 1/|\operatorname{Re}(p)| = 1/\sigma$, tăng $|\operatorname{Re}(p)|$ giúp đường bao mũ tắt nhanh hơn ($t_s \approx 4\tau$ giảm), còn $|\operatorname{Im}(p)| = \omega_d$ quyết định tốc độ dao động. Các phương án nhiễu mắc bẫy nhầm $|\operatorname{Re}(p)|$ gây dao động nhanh hơn, đảo chiều biến thiên $\tau$, hoặc gán sai $t_s$ và độ vọt lố theo $|\operatorname{Im}(p)|$. — **[Nguồn: Lecture 8 – Mục 8.5 / Slide 35]**
- **Câu 125 — Đáp án: B** *(Độ khó: Khó)* — Xuất phát từ $du/dt=K_p\,de/dt+K_i e+K_d\,d^2e/dt^2$ với $d^2e/dt^2\approx(e(k)-2e(k-1)+e(k-2))/T^2$, dạng gia số chỉ cần lưu 3 mẫu sai lệch gần nhất; mẫu số là $T^2$ chứ không phải $T$ và dấu giữa hai số hạng đầu là dấu trừ. — **[Nguồn: Lecture 5 – Mục 6–7 / Slide 42–44, 49–50]**
- **Câu 126 — Đáp án: A** *(Độ khó: Khó)* — Khóa chéo vật lý mắc tiếp điểm thường đóng (NC) phụ của công-tắc-tơ này nối tiếp với cuộn dây đối nghịch để ngăn đóng đồng thời ngay cả khi lỗi logic. Riêng nút dừng khẩn cấp (E-stop) chỉ tạo tín hiệu điều khiển chứ không phải thiết bị cắt nguồn động lực, nên vẫn bắt buộc phải có công tắc ngắt nguồn vật lý. Các phương án nhiễu bỏ qua yêu cầu an toàn hoặc dùng sai tiếp điểm NO. — **[Nguồn: Lecture 6 – Mục 6.6 / Slide 36]**
- **Câu 127 — Đáp án: C** *(Độ khó: Trung bình)* — Dòng thông tin gồm tín hiệu đo/giao tiếp công suất thấp (`4–20 mA`, `0–10 V`, xung số, `UART`, `RS232`, `RS485`, `Modbus`, `CAN`, `one-wire`) và lệnh điều khiển (`ON/OFF`, `PWM`, analog); còn dòng năng lượng đi theo chuỗi Nguồn → Power Interface → Actuator → Plant. Các phương án khác nhầm lẫn giữa hai dòng này. — **[Nguồn: Lecture 3 – Mục 3.1 / Slide 4]**
- **Câu 128 — Đáp án: D** *(Độ khó: Khó)* — `Start Time` (thường là 0) và `Stop Time` (ví dụ 10 s) xác định khoảng thời gian mô phỏng, còn `Solver Type` lựa chọn chế độ bước `Fixed-step` hay `Variable-step` đi kèm `Solver`, `Step Size` và `Max Step Size`. Các phương án còn lại tráo đổi chức năng giữa giới hạn thời gian và thuật toán tích phân. — **[Nguồn: Lecture 1 – Mục 1.5 / Slide 38]**
- **Câu 129 — Đáp án: A** *(Độ khó: Dễ)* — Solenoid: dòng điện qua cuộn dây sinh lực điện từ $F=B^2A/(2\mu_0)$ hút lõi sắt từ theo chiều tịnh tiến, chỉ hai vị trí đóng/mở (on/off) cho van điện từ, chốt khóa cửa; lò xo kéo hồi vị khi mất điện. — **[Nguồn: Lecture 13 – Mục 13.2 / Slide 32, 41]**
- **Câu 130 — Đáp án: B** *(Độ khó: Dễ)* — Bộ điều khiển PI viết lại là $(K_p s + K_i)/s$, bổ sung một cực tại gốc $s=0$ và một điểm không $z = -K_i/K_p$, làm tăng bậc phương trình đặc trưng thành $sD(s) + (K_p s + K_i)N(s) = 0$. Ngược lại, PD chỉ thêm một điểm không $z = -K_p/K_d$ và không tăng bậc. Các phương án nhiễu tráo đổi PI–PD hoặc sai dấu và bậc. — **[Nguồn: Lecture 10 – Mục 4 / Slide 20–21]**
- **Câu 131 — Đáp án: C** *(Độ khó: Dễ)* — Chuỗi đo lường là chuỗi cộng dồn sai số của từng khâu; smart sensor tích hợp trọn cảm biến + điều hòa + ADC + giao tiếp số (I²C/SPI) trong một gói, khác transducer thuần chỉ chuyển đổi giữa các dạng năng lượng. — **[Nguồn: Lecture 12 – Mục 12.1 / Slide 5–6]**
- **Câu 132 — Đáp án: C** *(Độ khó: Trung bình)* — Khoảng cách gốc–cực bằng $\omega_n$, còn $\cos\theta=\sigma/\omega_n=\zeta$ với $\theta$ đo từ trục thực âm; dùng $\omega_d$ làm bán kính hay dùng $\sin$ với $\sigma$ đều là các hoán đổi bẫy điển hình. — **[Nguồn: Lecture 9 – Mục 9.4 / Slide 19–20]**
- **Câu 133 — Đáp án: A** *(Độ khó: Dễ)* — Bàn đạp ga là đại lượng người điều khiển trực tiếp thao tác để thay đổi trạng thái hệ nên là biến thao tác; tốc độ xe mới là biến điều khiển, độ dốc và gió là nhiễu, tốc độ đặt là tín hiệu tham chiếu. — **[Nguồn: Lecture 2 – Mục 2.1 / Slide 9–10]**
- **Câu 134 — Đáp án: D** *(Độ khó: Khó)* — Cực thực bổ sung trễ pha tối đa $-90^\circ$ làm giảm PM và GM (kém ổn định hơn); điểm không LHP tạo sớm pha tối đa $+90^\circ$ giúp tăng PM (cải thiện độ ổn định tương đối) khi đặt gần vùng cắt biên $\omega_{gc}$. — **[Nguồn: Lecture 11 – Mục 11.7 / Slide 22, 34, 48, 64]**
- **Câu 135 — Đáp án: C** *(Độ khó: Dễ)* — Khi bộ điều khiển chỉ có một ngưỡng chuyển trạng thái duy nhất, nhiễu đo dù rất nhỏ quanh giá trị đặt cũng đủ đẩy tín hiệu vượt qua lại ngưỡng liên tục, sinh hiện tượng chattering với tần số đóng cắt $f_{\text{switch}}$ rất cao và rút ngắn nhanh tuổi thọ tiếp điểm theo $t_{\text{life}} = N_{\max}/f_{\text{switch}}$. Ngược lại, dải trễ lớn giúp giảm tần suất đóng cắt chứ không gây chattering; hai phương án còn lại không đúng cơ chế. — **[Nguồn: Lecture 14 – Mục 14.2 / Slide 14]**
- **Câu 136 — Đáp án: B** *(Độ khó: Trung bình)* — Thời gian đỉnh $t_p$ là thời điểm đạt đỉnh cực đại đầu tiên nên chỉ định nghĩa cho hệ có dao động $0<\zeta<1$; công thức xấp xỉ $t_r \approx 1.8/\omega_n$ (theo slide môn học) chỉ áp dụng cho khoảng tăng 0–100% của hệ thiếu giảm chấn, còn đo tới dải dung sai là bài của thời gian xác lập. — **[Nguồn: Lecture 4 – Mục 4 / Slide 25–26]**
- **Câu 137 — Đáp án: D** *(Độ khó: Khó)* — Ở phương pháp vòng kín, Z-N đặt $K_i=K_d=0$ rồi tăng $K_p$ đến khi dao động đều biên độ để thu $K_u, P_u$; tiếp tuyến Z-N vẽ tại điểm uốn có độ dốc lớn nhất chứ không từ gốc tọa độ, và phương pháp có thể thất bại trên hệ rất phi tuyến hoặc hệ vốn bất ổn. — **[Nguồn: Lecture 5 – Mục 5 / Slide 32, 34, 37]**
- **Câu 138 — Đáp án: A** *(Độ khó: Trung bình)* — Phân nhánh/hội tụ OR biểu diễn bằng một đường ngang đơn mang ý nghĩa chọn lọc (selection), còn phân nhánh/hội tụ AND biểu diễn bằng hai đường ngang song song mang ý nghĩa thực thi song song đồng thời (simultaneous). Các đáp án nhiễu tráo ngược ký hiệu hoặc bịa quy ước sai. — **[Nguồn: Lecture 6 – Mục 6.5 / Slide 29]**
- **Câu 139 — Đáp án: C** *(Độ khó: Dễ)* — Khi $y(0)=y'(0)=\dots=y^{(n-1)}(0)=0$, mọi số hạng chứa điều kiện đầu đều triệt tiêu, giúp $\mathcal{L}\{d^n y/dt^n\}=s^n Y(s)$ và chuyển phương trình vi phân thành phương trình đại số. Các đáp án nhiễu nhầm số mũ thành hệ số nhân, đảo thành phép chia hoặc hụt bậc. — **[Nguồn: Lecture 7 – Mục 7.4 / Slide 28]**
- **Câu 140 — Đáp án: D** *(Độ khó: Trung bình)* — MATLAB/Simulink là công cụ phân tích, mô phỏng và đánh giá hệ thống, nhưng không thay thế được hiểu biết lý thuyết điều khiển; Command Window mới là nơi gõ lệnh trực tiếp còn Script dùng để lưu chuỗi lệnh. — **[Nguồn: Lecture 1 – Mục 1.5 / Slide 26–28, 50]**
- **Câu 141 — Đáp án: D** *(Độ khó: Dễ)* — Nghiệm của mẫu số $D(s)=0$ (các cực) sinh ra các số hạng mũ quyết định tính ổn định và tốc độ suy giảm, còn nghiệm của tử số $N(s)=0$ (các điểm không) thay đổi hệ số trọng số nên định hình đáp ứng quá độ mà không đổi ổn định. Các phương án nhiễu đảo vai trò cực–không, gộp $N(s)$ vào phương trình đặc trưng, hoặc gán sai vai trò độ lợi xác lập và chu kỳ dao động. — **[Nguồn: Lecture 8 – Mục 8.4 / Slide 20, 32]**
- **Câu 142 — Đáp án: D** *(Độ khó: Trung bình)* — Động học chỉ mô tả hình học chuyển động (vị trí, vận tốc, gia tốc) không xét lực gây ra, còn động lực học mô tả quan hệ giữa lực, mô-men và sự thay đổi trạng thái chuyển động của hệ. — **[Nguồn: Lecture 3 – Mục 3.2 / Slide 15]**
- **Câu 143 — Đáp án: C** *(Độ khó: Khó)* — Trường hợp đặc biệt 1 (số $0$ đơn lẻ ở cột đầu, hàng không toàn $0$) được xử lý bằng cách thay $0$ bằng $\varepsilon > 0$, lập tiếp các hàng theo $\varepsilon$ rồi xét dấu khi $\varepsilon \to 0^+$. Phương án dùng đa thức phụ $A(s)$ là bẫy nhầm sang trường hợp đặc biệt 2 (hàng toàn $0$); hai phương án còn lại đều sai quy tắc đại số. — **[Nguồn: Lecture 9 – Mục 9.5 / Slide 34–35]**
- **Câu 144 — Đáp án: A** *(Độ khó: Trung bình)* — Cơ cấu chấp hành (Actuator) biến đổi lệnh từ bộ điều khiển thành tác động vật lý (cơ, nhiệt, điện từ) lên đối tượng. Controller xử lý thuật toán (như PID), Sensor chuyển đại lượng vật lý thành tín hiệu điện, còn Plant là bản thân quá trình cần điều khiển. — **[Nguồn: Lecture 2 – Mục 2.4 / Slide 21]**
- **Câu 145 — Đáp án: C** *(Độ khó: Khó)* — Mạng R-2R chỉ cần đúng hai giá trị điện trở $R$ và $2R$; DAC kiểu PWM + lọc RC đánh đổi: RC lớn giảm gợn $\Delta V$ nhưng $t_s\approx 4RC$ chậm, cần $f_c\ll f_{PWM}$; vòng điều khiển trong Timer ISR (đọc ADC → tính $u$ → ghi DAC/PWM) phải thỏa $t_{exec}\ll T$. — **[Nguồn: Lecture 13 – Mục 13.5 / Slide 73–76, 78, 81]**
- **Câu 146 — Đáp án: D** *(Độ khó: Trung bình)* — Nhiều chỉ tiêu cùng ràng buộc một tham số thì phải chọn điều kiện chặt hơn, miền đặt cực khả thi là phần giao của các miền; thực hành tốt là đặt cực lùi sâu vào trong có biên dự phòng thay vì sát biên. — **[Nguồn: Lecture 10 – Mục 2–3 / Slide 11, 16–18]**
- **Câu 147 — Đáp án: C** *(Độ khó: Khó)* — Lệnh `margin(sys)` trong MATLAB trả `Gm` là hệ số biên tuyến tính (cần đổi `20*log10(Gm)` ra dB), `Pm` bằng độ, `Wcg` là tần số tại nơi đo gain margin (tức $\omega_{pc}$ nơi pha $-180^\circ$), và `Wcp` là tần số tại nơi đo phase margin (tức $\omega_{gc}$ nơi biên độ $0$ dB). Các phương án nhiễu mắc đúng các lỗi đọc nhầm phổ biến nhất. — **[Nguồn: Lecture 11 – Mục 11.6 / Slide 55–56]**
- **Câu 148 — Đáp án: A** *(Độ khó: Trung bình)* — ADC SAR ($10\text{–}16$ bit) chuyển đổi nhanh nên phù hợp đo tín hiệu biến thiên nhanh trong các vòng lặp điều khiển động; ADC Sigma-Delta đạt độ phân giải cao ($16\text{–}24$ bit) nhưng tốc độ thấp hơn, thích hợp cho đại lượng chậm như nhiệt độ hay lực cân chính xác. Cả hai đều tuân thủ công thức lượng tử $q = V_{\text{ref}}/2^N$ (không phải $2^N-1$ hay $2^{N-1}$) và không bắt buộc có cùng tốc độ. — **[Nguồn: Lecture 12 – Mục 12.6 / Slide 129]**
- **Câu 149 — Đáp án: B** *(Độ khó: Trung bình)* — Tần số dao động riêng $\omega_n=\sqrt{k/m}$ quyết định tốc độ đáp ứng tự nhiên, còn tỉ số giảm chấn $\zeta=\frac{c}{2\sqrt{mk}}$ quyết định mức dập tắt dao động; hoán đổi hai vai trò này là bẫy phổ biến. — **[Nguồn: Lecture 4 – Mục 2 / Slide 13–14]**
- **Câu 150 — Đáp án: B** *(Độ khó: Dễ)* — Bộ điều khiển On-Off chỉ có hai trạng thái ngõ ra nên rất đơn giản, rẻ tiền và không cần tinh chỉnh hệ số phức tạp; tuy nhiên do tác động nhảy bậc nên biến điều khiển luôn dao động quanh giá trị đặt và làm hao mòn nhanh tiếp điểm cơ khí (như relay/contactor). Các phương án nhiễu mô tả sai bản chất dao động, độ phức tạp tính toán và phạm vi ứng dụng thực tế của bộ On-Off. — **[Nguồn: Lecture 14 – Mục 14.1 / Slide 8]**
- **Câu 151 — Đáp án: A** *(Độ khó: Khó)* — Với cấu hình `Q1+Q4` quay thuận và `Q2+Q3` quay nghịch, hai nhánh nối tiếp với nguồn là `(Q1, Q2)` và `(Q3, Q4)`. Do đó đóng đồng thời `Q1+Q2` hoặc `Q3+Q4` sẽ nối tắt trực tiếp nguồn xuống đất gây ngắn mạch (shoot-through) phá hủy linh kiện. Đóng cặp cùng phía `Q2+Q4` ngắn mạch hai đầu động cơ tạo hãm động năng (brake), còn mở hết cả bốn khóa để động cơ trôi tự do (coast). Các phương án nhiễu hoán đổi sai hoặc hợp thức hóa trạng thái ngắn mạch nguy hiểm. — **[Nguồn: Lecture 13 – Mục 13.4 / Slide 65]**
- **Câu 152 — Đáp án: C** *(Độ khó: Trung bình)* — Gia tốc kế đo cả chuyển động lẫn trọng lực ($a_x=a+g\sin\theta$): ổn định góc dài hạn khi tĩnh nhưng nhiễu khi rung; gyro đo tốc độ góc qua lực Coriolis: ổn định ngắn hạn nhưng tích phân sinh trôi góc; complementary filter phối trọng số lớn cho gyro (0.98) và nhỏ cho gia tốc kế (0.02). — **[Nguồn: Lecture 12 – Mục 12.2 / Slide 45–49]**
- **Câu 153 — Đáp án: B** *(Độ khó: Trung bình)* — $\text{GM}_{\text{dB}}$ tính tại tần số cắt pha $\omega_{pc}$ ($\angle G = -180^\circ$) và $\text{PM}$ tính tại tần số cắt biên $\omega_{gc}$ ($|G|=1$, tức $0$ dB); hệ ổn định khi $\text{GM}>0$ dB và $\text{PM}>0^\circ$ (thực tế thường chọn $\text{GM}\ge 6$ dB, $\text{PM}\ge 30^\circ\text{–}45^\circ$). Các phương án nhiễu tráo chéo $\omega_{gc}/\omega_{pc}$, sai dấu công thức, hoặc đo tại $-3$ dB. — **[Nguồn: Lecture 11 – Mục 11.5 / Slide 48]**
- **Câu 154 — Đáp án: B** *(Độ khó: Trung bình)* — Cần $\text{BW}_{act}\ge(3\text{–}5)f_{loop}$ để cơ cấu chấp hành không gây trễ pha làm mất ổn định vòng lặp; trên đặc tuyến phải phân biệt vùng liên tục (dưới $T_{rated},\omega_{rated}$) với vùng mô-men đỉnh chỉ được hoạt động ngắn hạn tránh quá nhiệt. — **[Nguồn: Lecture 13 – Mục 13.3 / Slide 53–54]**
- **Câu 155 — Đáp án: B** *(Độ khó: Khó)* — Bậc lọc tăng (2, 4) cho dốc $-40, -80\text{ dB/dec}$ gắt hơn nhưng trễ pha tại $f_c$ tăng lên $-90^\circ, -180^\circ$ ăn mòn dự trữ pha; $f_s$ thấp gây trễ vòng + aliasing, nên thường chọn $f_s\approx(10\text{–}20)f_{bw}$, còn chọn $f_s$ quá cao lại tốn CPU/bus và khuếch đại nhiễu ở khâu vi phân D. — **[Nguồn: Lecture 12 – Mục 12.5–12.6 / Slide 105, 108, 118–119]**
- **Câu 156 — Đáp án: D** *(Độ khó: Trung bình)* — Xung impulse càng hẹp thì biên độ càng lớn nhưng diện tích được bảo toàn; ramp tăng tuyến tính theo thời gian chứ không giữ biên độ, tam giác tăng rồi giảm tuyến tính chứ không giữ giá trị. — **[Nguồn: Lecture 4 – Mục 3 / Slide 18–23]**
- **Câu 157 — Đáp án: B** *(Độ khó: Dễ)* — Với $u\in\{0,1\}$, công suất tác động $P=uP_{\max}$; điều khiển nhị phân hợp với tiến trình chậm quán tính lớn và cơ cấu on/off (lò nhiệt, tủ lạnh, bơm bồn), chấp nhận dao động nhỏ quanh điểm đặt nhưng không phù hợp định vị chính xác cao (vd $\pm 0.1^\circ$). — **[Nguồn: Lecture 14 – Mục 14.1 / Slide 5, 7, 9]**
- **Câu 158 — Đáp án: D** *(Độ khó: Khó)* — PID gia số tính mức thay đổi $\Delta u(k)$ rồi cộng vào $u(k-1)$, nhờ đó không phải duy trì thanh ghi tổng tích phân lớn, rất thuận lợi cho chống bão hòa tích phân, chuyển chế độ tay/tự động êm (bumpless transfer) và giới hạn tốc độ thay đổi đầu ra (rate limiting). Các phương án còn lại thổi phồng sai bản chất kỹ thuật. — **[Nguồn: Lecture 5 – Mục 5.6 / Slide 45]**
- **Câu 159 — Đáp án: D** *(Độ khó: Khó)* — Từ $e^{-t/\tau}\le\Delta$ suy ra $t_s=\tau\ln(1/\Delta)$: với $\Delta=5\%$ là $\tau\ln 20\approx 3\tau$, với $\Delta=2\%$ là $\tau\ln 50\approx 4\tau$; ở hệ bậc 2 thiếu giảm chấn thay $\tau$ bằng $1/(\zeta\omega_n)$. — **[Nguồn: Lecture 8 – Mục 8.5 / Slide 36–38]**
- **Câu 160 — Đáp án: C** *(Độ khó: Khó)* — Với $R_1, R_2$ ở nhánh trái và $R_3, R_4$ ở nhánh phải, điện áp hai nút giữa bằng nhau khi $\frac{R_2}{R_1+R_2} = \frac{R_4}{R_3+R_4}$, rút gọn thành $R_1 R_4 = R_2 R_3$. Mạch INA 3 op-amp được dùng phía sau vì có trở kháng vào rất cao (không làm tải lệch cầu), CMRR cao khử nhiễu đồng pha tốt và chỉnh độ lợi thuận tiện qua một điện trở duy nhất $G = 1 + 2R/R_g$. Các phương án nhiễu dùng sai điều kiện cân bằng (kể cả bẫy phổ biến $R_1 R_3 = R_2 R_4$) và gán sai chức năng của INA. — **[Nguồn: Lecture 12 – Mục 12.4 / Slide 89, 92–93]**
- **Câu 161 — Đáp án: C** *(Độ khó: Dễ)* — Các lý do ứng dụng điều khiển tự động đều hướng tới giảm tải, thay thế con người, chống nhiễu, thích nghi biến thiên và cải thiện chất lượng đáp ứng; việc tăng khối lượng cơ khí và chi phí là hệ quả tiêu cực, không phải lý do ứng dụng. — **[Nguồn: Lecture 2 – Mục 2.1 / Slide 5]**
- **Câu 162 — Đáp án: C** *(Độ khó: Trung bình)* — Mô hình toán học phục vụ bốn vai trò: dự đoán (Predict), mô phỏng (Simulate), phân tích (Analyze) và thiết kế (Design), tách biệt rõ Kinematics và Dynamics. Thực tế Plant luôn có các đặc tính như tốc độ đáp ứng, độ trễ (delay), hệ số khuếch đại (gain), quán tính (inertia) và tính phi tuyến (nonlinearity). — **[Nguồn: Lecture 3 – Mục 3.2 / Slide 15]**
- **Câu 163 — Đáp án: D** *(Độ khó: Trung bình)* — Tăng $K_d$ ít đổi thời gian tăng, giảm vọt lố và giảm thời gian xác lập nhưng không ảnh hưởng sai số xác lập; tăng $K_p$ làm tăng vọt lố, còn tăng $K_i$ mới triệt tiêu được $e_{ss}$ nhưng làm tăng thời gian xác lập. — **[Nguồn: Lecture 5 – Mục 3 / Slide 19]**
- **Câu 164 — Đáp án: C** *(Độ khó: Trung bình)* — PID thêm 1 cực tại gốc làm PT đặc trưng thành $sD(s)+(K_d s^2+K_p s+K_i)N(s)=0$, nâng Type thêm 1 để xóa $e_{ss}$ nấc, đồng thời tử của $G_c$ thêm 2 điểm không vào hàm truyền kín. — **[Nguồn: Lecture 10 – Mục 4 / Slide 22]**
- **Câu 165 — Đáp án: C** *(Độ khó: Dễ)* — Loại không trễ chỉ có 1 khối quyết định ($y<r?$); loại có trễ hysteresis dùng 2 khối quyết định nối tiếp ($y<y_L?\to u=1$; nếu không, $y>y_H?\to u=0$; cả hai sai thì giữ nguyên trạng thái $u$ hiện tại) — đó chính là "tính có nhớ" của bộ. — **[Nguồn: Lecture 14 – Mục 14.2 / Slide 11, 13, 20–21]**
- **Câu 166 — Đáp án: B** *(Độ khó: Trung bình)* — Chế độ thiếu giảm chấn cho tốc độ đáp ứng nhanh nên được dùng phổ biến nhất thực tế dù kèm vọt lố; chế độ quá giảm chấn tiến chậm và không dao động, không phải nhanh nhất. — **[Nguồn: Lecture 4 – Mục 2 / Slide 15]**
- **Câu 167 — Đáp án: D** *(Độ khó: Trung bình)* — Dấu của GM/PM phân định ổn định (dương), ổn định biên (bằng 0) và mất ổn định (âm); mục tiêu thực tế $\text{GM}\ge 6\text{ dB}, \text{PM}\ge 30^\circ\text{–}45^\circ$ — dự trữ càng lớn hệ càng tắt dần tốt, ít dao động nhưng đáp ứng chậm hơn. — **[Nguồn: Lecture 11 – Mục 11.5 / Slide 50]**
- **Câu 168 — Đáp án: D** *(Độ khó: Dễ)* — Biến đổi Laplace biến phương trình vi phân thành phương trình đại số trong $s$, tránh phải tích phân trực tiếp theo thời gian; điều kiện đầu vẫn phải biết và phương pháp không xử lý được hệ phi tuyến một cách tổng quát. — **[Nguồn: Lecture 7 – Mục 7.1 / Slide 4–5]**
- **Câu 169 — Đáp án: D** *(Độ khó: Dễ)* — Nghiệm đơn tại gốc cùng cặp cực LHP cho hệ ổn định biên: đáp ứng tự nhiên không phân kỳ nhưng không tắt về 0; hệ chỉ ổn định tiệm cận khi mọi cực có phần thực âm chặt. — **[Nguồn: Lecture 9 – Mục 9.3 / Slide 13, 15]**
- **Câu 170 — Đáp án: A** *(Độ khó: Trung bình)* — PID lý tưởng mắc song song ba khâu nên hàm truyền là tổng $C(s)=K_p+\frac{K_i}{s}+K_ds$ (tích phân thành $1/s$, đạo hàm thành nhân $s$), không phải tích ba khâu hay phân thức đảo. — **[Nguồn: Lecture 8 – Mục 8.2 / Slide 13]**
- **Câu 171 — Đáp án: D** *(Độ khó: Dễ)* — Hai hình thức bổ sung nhau chứ không thay thế nhau: logic tuần tự quản lý các bước rời rạc (tầng, cửa, chiều đi) còn điều khiển liên tục tạo biên dạng tốc độ mượt cho cabin; hoán đổi vai trò hai loại là bẫy phổ biến. — **[Nguồn: Lecture 6 – Mục 1 / Slide 4]**
- **Câu 172 — Đáp án: D** *(Độ khó: Trung bình)* — Tăng tần số PWM giảm gợn dòng $\Delta I$ nhưng tăng tổn hao chuyển mạch; chọn $f>20\text{ kHz}$ để vượt ngưỡng thính giác tránh tiếng rít; BJT điều khiển bằng dòng cực B ($I_B\ge I_C/\beta_f$), MOSFET điều khiển bằng điện áp cực G với dòng tĩnh bằng 0, tổn hao dẫn $I^2R_{DS(on)}$. — **[Nguồn: Lecture 13 – Mục 13.4 / Slide 60–62]**
- **Câu 173 — Đáp án: B** *(Độ khó: Dễ)* — Theo quy ước SFC/Grafcet, bước khởi tạo dùng hình chữ nhật viền đôi (như `S0`), bước thường dùng hình chữ nhật viền đơn (như `S1`), và chuyển tiếp là thanh ngang cắt ngang đường nối. Hình thoi, hình bầu dục thuộc ký hiệu lưu đồ (flowchart), không phải SFC. — **[Nguồn: Lecture 6 – Mục 6.4 / Slide 24]**
- **Câu 174 — Đáp án: A** *(Độ khó: Trung bình)* — Giá trị cốt lõi của Routh–Hurwitz là kiểm tra ổn định đại số trực tiếp từ hệ số (đặc biệt hữu ích bậc $\ge 3$); khi lập bảng phải chuẩn hóa $a_n>0$ rồi xếp xen kẽ hai hàng đầu, hoàn toàn không cần tìm nghiệm. — **[Nguồn: Lecture 9 – Mục 9.5 / Slide 26, 28–31]**
- **Câu 175 — Đáp án: A** *(Độ khó: Trung bình)* — BLDC chuyển mạch 6 bước xoay từ trường stator từng góc $60^\circ$ theo tín hiệu Hall; microstepping cấp dòng sin/cos vào hai pha để dừng giữa các bước đầy nên quay êm mịn hơn nhưng giảm mô-men giữ tại mỗi bước. — **[Nguồn: Lecture 13 – Mục 13.2 / Slide 21, 24]**
- **Câu 176 — Đáp án: C** *(Độ khó: Trung bình)* — Các tín hiệu chuẩn phổ biến trong khảo sát đáp ứng thời gian bao gồm Step (nấc), Ramp (dốc), Impulse (xung), Multi-step, Triangle và Sinusoidal. Sai số xác lập được định nghĩa là $e_{ss} = \lim_{t\to\infty} e(t) = r_{ss} - y_{ss}$, không phải tổng $r_{ss}+y_{ss}$ hay đo tại đỉnh vọt lố. — **[Nguồn: Lecture 4 – Mục 3–4 / Slide 18–23, 30]**
- **Câu 177 — Đáp án: B** *(Độ khó: Khó)* — Vì $D\le 1$ nên $r$ không thể vượt $T_\infty=T_a+K$; quy trình thermostat phần cứng 4 bước nối tiếp: từ tuổi thọ relay suy ra $W$ → cặp ngưỡng nhiệt $(y_L,y_H)$ → cặp ngưỡng áp $(V_L,V_H)$ → tính $(R_1,R_2,V_{\text{ref}})$ và tầng NPN lái relay. — **[Nguồn: Lecture 14 – Mục 14.4 / Slide 43, 45–46]**
- **Câu 178 — Đáp án: A** *(Độ khó: Dễ)* — Bản chất của công nghệ hệ thống điều khiển là nghiên cứu cơ chế giúp hệ thống tự động đạt và duy trì hành vi mong muốn mà không cần sự can thiệp liên tục từ con người. Các phương án còn lại nhầm sang tối ưu cơ khí thuần túy, thiết kế mạch điện tử công suất đơn lẻ, hoặc chỉ dừng ở giao diện giám sát chỉnh tay. — **[Nguồn: Lecture 1 – Mục 1.1 / Slide 2]**
- **Câu 179 — Đáp án: A** *(Độ khó: Trung bình)* — Khâu cực thực bậc nhất giữ $0$ dB dưới $\omega_p$, gãy xuống $-20$ dB/dec trên $\omega_p$, và pha đi tuyến tính $0^\circ \to -45^\circ(\omega_p) \to -90^\circ$ với dốc $-45^\circ$/dec trên $[\omega_p/10, 10\omega_p]$; khâu điểm không thực mang dấu ngược lại. Các phương án nhiễu nhầm sang bậc hai ($-40$ dB/dec), đảo dấu cực–không, hoặc thu hẹp sai dải tần xấp xỉ pha. — **[Nguồn: Lecture 11 – Mục 11.3 / Slide 22, 34]**
- **Câu 180 — Đáp án: A** *(Độ khó: Dễ)* — Ghép nối đúng bản chất tín hiệu: vòng 4–20 mA qua điện trở tải thành điện áp rồi vào ADC; encoder xung vuông pha vào bộ đếm/timer; IMU số dùng bus I²C/SPI/UART; công tắc hành trình là tín hiệu mức vào ngõ số. — **[Nguồn: Lecture 12 – Mục 12.1 / Slide 7, 11–12]**
- **Câu 181 — Đáp án: B** *(Độ khó: Dễ)* — Nghiệm của $D(s)=0$ là các cực, quyết định đáp ứng tự nhiên; quy ước giản đồ vẽ cực bằng `×` và điểm không bằng `○`; phương trình đặc trưng không phải dùng để tìm độ lợi tĩnh DC. — **[Nguồn: Lecture 8 – Mục 8.4 / Slide 19, 22]**
- **Câu 182 — Đáp án: C** *(Độ khó: Trung bình)* — Quán tính mô tả khả năng chống lại thay đổi nhanh của ngõ vào; delay là khoảng trễ trước khi đáp ứng bắt đầu, gain là độ mạnh ngõ ra, phi tuyến là quan hệ vào ra phụ thuộc điểm làm việc — các khái niệm dễ lẫn với nhau. — **[Nguồn: Lecture 3 – Mục 3.2 / Slide 9–13]**
- **Câu 183 — Đáp án: C** *(Độ khó: Trung bình)* — Trong SFG, nút (node) biểu diễn tín hiệu (mang tên tín hiệu), nhánh (branch) biểu diễn khối hệ thống (mang hàm truyền/tên khối), và phép cộng ngầm tại nút luôn là tổng dương (không có nút dấu trừ như summing junction). Ba phương án nhiễu đảo ngược ý nghĩa nút/nhánh hoặc quy ước dấu. — **[Nguồn: Lecture 2 – Mục 2.7 / Slide 45]**
- **Câu 184 — Đáp án: D** *(Độ khó: Trung bình)* — Khâu D phản ứng theo tốc độ thay đổi sai lệch nên tăng giảm chấn, giảm độ vọt lố và rút ngắn thời gian quá độ; tuy nhiên phép đạo hàm khuếch đại mạnh nhiễu đo tần số cao và không tác động đến sai lệch xác lập $e_{ss}$. Các đáp án nhiễu nhầm vai trò giữa I và D hoặc đảo ngược tính chất lọc nhiễu và giảm chấn. — **[Nguồn: Lecture 5 – Mục 5.2 / Slide 14]**
- **Câu 185 — Đáp án: B** *(Độ khó: Dễ)* — Biến đổi Laplace một phía tích phân từ $0$ đến $\infty$ với giả thiết nhân quả $f(t)=0$ khi $t<0$, còn biến phức là $s=\sigma+j\omega$. Các phương án nhiễu thu hẹp $s$ về thuần thực hoặc thuần ảo, đảo miền thời gian, hoặc nhầm sang biến đổi rời rạc. — **[Nguồn: Lecture 7 – Mục 7.1 / Slide 6–7]**
- **Câu 186 — Đáp án: B** *(Độ khó: Trung bình)* — Quy trình 10 bước yêu cầu kiểm tra ổn định (Routh–Hurwitz) rồi mô phỏng kiểm chứng bước nhảy bằng `tf, feedback, pzmap, pole, step, stepinfo`; nếu đáp ứng thực chưa đạt chỉ tiêu (vd do zero) phải quay vòng lặp thiết kế cực. — **[Nguồn: Lecture 10 – Mục 5–6 / Slide 36–39, 41–42]**
- **Câu 187 — Đáp án: C** *(Độ khó: Dễ)* — Đạo hàm bậc nhất của vị trí là vận tốc góc, đạo hàm bậc hai của vị trí là gia tốc góc — tức tốc độ biến thiên của vị trí và của vận tốc; các cách ghép còn lại đều sai thứ tự hoặc sai đại lượng. — **[Nguồn: Lecture 4 – Mục 2 / Slide 9]**
- **Câu 188 — Đáp án: A** *(Độ khó: Khó)* — Mạch Schmitt trigger đảo dùng hồi tiếp dương (không phải hồi tiếp âm) để tạo hai ngưỡng chuyển mạch phân biệt. Với $k = \frac{R_1}{R_1 + R_2}$, ở nguồn đối xứng $\pm V_{\text{sat}}$ (chân $R_1$ nối đất) ta có $V_H = +V_{\text{sat}}k$ và $V_L = -V_{\text{sat}}k$ nên $\Delta V = 2V_{\text{sat}}k$. Ở nguồn đơn cực ($0$ đến $V_{\text{out}}$), biên độ dịch tổng là $V_{\text{out}}$ thay vì $2V_{\text{sat}}$ nên $k = \frac{V_H - V_L}{V_{\text{out}}}$ (không có hệ số $2$). — **[Nguồn: Lecture 14 – Mục 14.3 / Slide 29, 33]**
- **Câu 189 — Đáp án: A** *(Độ khó: Dễ)* — Vì $y(t)=\sum C_i e^{p_i t}$, cực có $|\sigma_i|$ càng lớn tắt càng nhanh, nên cặp cực gần trục ảo nhất quyết định hành vi quá độ chủ đạo và cho phép quy về mô hình bậc 2 chuẩn. — **[Nguồn: Lecture 10 – Mục 1 / Slide 6]**
- **Câu 190 — Đáp án: C** *(Độ khó: Trung bình)* — Cơ cấu điểm ME2009 gồm: lý thuyết (thi cuối kỳ MCQ 70 phút) 50%, giữa kỳ 0%, thí nghiệm/thực tập xưởng 30% và bài tập lớn 20%. Ba phương án nhiễu sai lệch về hình thức thi, thời lượng làm bài hoặc tỷ trọng giữa kỳ và thí nghiệm. — **[Nguồn: Lecture 1 – Mục 1.1 / Slide 5]**
- **Câu 191 — Đáp án: B** *(Độ khó: Trung bình)* — Mã trục quay (encoder) tạo dãy xung số tỉ lệ với góc quay; biến trở xuất tín hiệu điện trở tương tự, còn load cell xuất tín hiệu điện áp hoặc dữ liệu truyền thông chứ không phải khí nén. — **[Nguồn: Lecture 3 – Mục 3.3 / Slide 17–20]**
- **Câu 192 — Đáp án: A** *(Độ khó: Khó)* — Khi $r(t)$ thay đổi đột ngột dạng bước nhảy, sai lệch $e(t)=r(t)-y(t)$ có đạo hàm rất lớn tạo xung điều khiển (derivative kick). Thay thế $K_d\,de(t)/dt$ bằng đạo hàm trên tín hiệu đo $-K_d\,dy(t)/dt$ loại bỏ được cú nhảy này mà vẫn giữ tác dụng giảm chấn. Các phương án khác nhầm sang windup, nhiễu tải hoặc giải pháp sai bản chất. — **[Nguồn: Lecture 5 – Mục 5.6 / Slide 41]**
- **Câu 193 — Đáp án: A** *(Độ khó: Trung bình)* — PLC lập trình Ladder/SFC/Structured Text với I/O công nghiệp bền bỉ; relay logic chỉ đấu dây cứng phù hợp chuỗi rất nhỏ cố định, còn vi điều khiển nổi bật ở sự gọn nhẹ, chi phí thấp và khả năng tùy biến cao. — **[Nguồn: Lecture 6 – Mục 2 / Slide 13]**
- **Câu 194 — Đáp án: D** *(Độ khó: Trung bình)* — L298 dùng BJT nên sụt áp $2\text{–}4\text{ V}$, tỏa nhiệt cao; DRV8871 dùng MOSFET $R_{on}$ nhỏ, tích hợp mạch lái cổng, có thời gian chết (dead time) chống chập nhánh; cấu hình: stepper 2 pha dùng 2 cầu H, BLDC 3 pha dùng 3 nửa cầu, động cơ DC quay 1 chiều chỉ 1 MOSFET + flyback diode. — **[Nguồn: Lecture 13 – Mục 13.4 / Slide 66–67]**
- **Câu 195 — Đáp án: B** *(Độ khó: Khó)* — Với hệ $G(s)=\dfrac{1}{s(s-2)(s+4)}$ và điều khiển P thuần $K>0$, phương trình đặc trưng $s^3+2s^2-8s+K=0$ luôn có hệ số $-8<0$ (và phần tử hàng $s^1$ bằng $-8-K/2<0$ với mọi $K>0$) nên P thuần không ổn định hóa được; cần PD ($C(s)=as+b$) hoặc PID để đủ bậc tự do đưa mọi phần tử cột 1 bảng Routh về dương. — **[Nguồn: Lecture 9 – Mục 9.6 / Slide 39–44]**
- **Câu 196 — Đáp án: C** *(Độ khó: Dễ)* — Hệ bậc một $K/(\tau s+1)$: $K$ là độ lợi tĩnh DC (ngõ ra xác lập với nấc đơn vị), $\tau$ quyết định tốc độ xác lập; hệ bậc hai dạng chuẩn được đặc trưng bởi $\omega_n$ và $\zeta$; hoán đổi vai trò $K$ và $\tau$ là bẫy dễ mắc. — **[Nguồn: Lecture 8 – Mục 8.3 / Slide 16–17]**
- **Câu 197 — Đáp án: B** *(Độ khó: Trung bình)* — Với hồi tiếp âm, $E(s) = R(s) - H(s)Y(s)$ và $Y(s) = G(s)E(s)$, suy ra $(1 + G(s)H(s))Y(s) = G(s)R(s)$, nên $\frac{Y}{R} = \frac{G}{1+GH}$. Ngược lại hồi tiếp dương cho $\frac{G}{1-GH}$. Các phương án nhiễu nhầm dấu mẫu số hoặc tưởng rằng dấu chỉ đổi ở tử số. — **[Nguồn: Lecture 2 – Mục 2.5 / Slide 30]**
- **Câu 198 — Đáp án: D** *(Độ khó: Khó)* — Cầu 3 dây đặt $L_a, L_b$ vào hai nhánh đối xứng để sụt áp dây dẫn tự triệt tiêu nhau, $L_c$ đưa vào đầu đo trở kháng cao không mang dòng; phép triệt tiêu chỉ chính xác tuyệt đối khi cầu cân bằng ($R_3=R_t$) nên $R_3$ phải chọn gần giữa dải đo. — **[Nguồn: Lecture 12 – Mục 12.2 / Slide 29–31]**
- **Câu 199 — Đáp án: D** *(Độ khó: Trung bình)* — Hàm xung đơn vị có biến đổi Laplace là $1$ và thỏa tính chất lọc $\int_0^\infty f(t)\delta(t)dt=f(0)$. Do đó với đầu vào xung $U(s)=1$, đầu ra là $Y(s)=G(s)$ nên đáp ứng xung chính là $\mathcal{L}^{-1}\{G(s)\}$. Các phương án nhiễu sai giá trị tích phân hoặc nhầm sang đáp ứng nấc ($G(s)/s$). — **[Nguồn: Lecture 7 – Mục 7.2 / Slide 13]**
- **Câu 200 — Đáp án: A** *(Độ khó: Trung bình)* — Theo $\omega_r = \omega_n\sqrt{1-2\zeta^2}$ và $M_r = \frac{1}{2\zeta\sqrt{1-\zeta^2}}$, biểu thức dưới căn chỉ dương khi $\zeta < 1/\sqrt{2}$; khi $\zeta \to 0$ thì $\omega_r \to \omega_n$ và $M_r \to \infty$. Các phương án nhiễu đảo ngược bất đẳng thức $\zeta$, khẳng định $\omega_r > \omega_n$, hoặc gán sai đỉnh cộng hưởng cho $\zeta = 1$. — **[Nguồn: Lecture 11 – Mục 11.4 / Slide 43]**
